import json

MAC_DINH = {
    "DangKy": {"TrangThaiDangKy": "moi", "TrangThaiKhaiBao": "da_khai_bao", "TrangThaiTiepNhan": "nhan_mot_phan",
               "TrangThaiKiemTra": "chua_kiem_tra", "TrangThaiChapNhan": "chua_xet"},
    "TaiLieu": {"TrangThaiKiemTra": "chua_kiem_tra", "TrangThaiChapNhan": "chua_xet"},
    "VanBang": {"TrangThaiKhaiBao": "da_khai_bao", "TrangThaiKiemTra": "chua_kiem_tra"},
}
KHOA = {"DangKy": "MaDangKy", "TaiLieu": "MaTaiLieu", "VanBang": "MaVanBang", "HocVien": "MaHocVien"}


def _doc(s, ten):
    try:
        v = json.loads(s or "[]")
    except ValueError:
        raise ValueError(f"{ten} không phải JSON hợp lệ; kiểm tra đầu ra của khối LLM hợp nhất CRM.")
    if isinstance(v, dict):
        v = [v]
    if not isinstance(v, list) or not all(isinstance(r, dict) for r in v):
        raise ValueError(f"{ten} phải là mảng các dòng.")
    return v


def _cu(rows, khoa):
    return {str(r.get(khoa, "")).strip().lower(): r for r in (rows or []) if isinstance(r, dict) and str(r.get(khoa, "")).strip()}


def main(registration_rows: str, document_rows: str, credential_rows: str, student_rows: str, rows_json: str,
         old_reg: list, old_doc: list, old_vb: list, old_student: list, query: str) -> dict:
    da_sua = []

    def chot(tab, moi, cu_rows):
        cu = _cu(cu_rows, KHOA[tab])
        for r in moi:
            r.pop("row_number", None)
            dong_cu = cu.get(str(r.get(KHOA[tab], "")).strip().lower(), {})
            for cot, mac_dinh in MAC_DINH[tab].items():
                dung = str(dong_cu.get(cot, "") or "").strip() or mac_dinh
                if str(r.get(cot, "")) != dung:
                    da_sua.append(f"{tab}.{cot}: {r.get(cot, '')!r} -> {dung!r}")
                    r[cot] = dung
        return moi

    dk = chot("DangKy", _doc(registration_rows, "registration_rows"), old_reg)
    tl = chot("TaiLieu", _doc(document_rows, "document_rows"), old_doc)
    vb = chot("VanBang", _doc(credential_rows, "credential_rows"), old_vb)

    hv = _doc(student_rows, "student_rows")
    hv_cu = _cu(old_student, "MaHocVien")
    dong_y_moi = "đồng ý" in (query or "").lower()
    for r in hv:
        r.pop("row_number", None)
        cu = hv_cu.get(str(r.get("MaHocVien", "")).strip().lower(), {})
        if str(cu.get("DongYXuLyHoSo", "")) == "da_dong_y":
            dung = "da_dong_y"
        elif r.get("DongYXuLyHoSo") == "da_dong_y" and dong_y_moi:
            dung = "da_dong_y"
        else:
            dung = "chua_dong_y"
        if r.get("DongYXuLyHoSo") != dung:
            da_sua.append(f"HocVien.DongYXuLyHoSo: {r.get('DongYXuLyHoSo', '')!r} -> {dung!r}")
            r["DongYXuLyHoSo"] = dung
            for cot in ("ThoiDiemDongY", "BangChungDongY"):
                r[cot] = cu.get(cot, "")

    bn = _doc(rows_json, "rows_json")
    for r in bn:
        if r.get("trang_thai") != "Cho_kiem_tra":
            da_sua.append(f"BaiNop.trang_thai: {r.get('trang_thai', '')!r} -> 'Cho_kiem_tra'")
            r["trang_thai"] = "Cho_kiem_tra"

    out = lambda v: json.dumps(v, ensure_ascii=False)
    return {"registration_rows": out(dk), "document_rows": out(tl), "credential_rows": out(vb), "student_rows": out(hv), "rows_json": out(bn),
            "so_o_da_sua": len(da_sua), "ghi_chu_chot": "; ".join(da_sua)}
