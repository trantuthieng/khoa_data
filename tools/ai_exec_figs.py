"""Sơ đồ SVG minh họa cho khóa AI for Executives – Quản trị cho thuê văn phòng.

Mỗi hàm trả về một Fig (tools/compact_lessons.py): khung 720 px, màu tự đổi theo giao diện sáng/tối.
"""
from compact_lessons import Fig, chevrons


def fig_lo_trinh_6_cap():
    """6 cấp độ ứng dụng AI dành cho Giám đốc (Tổng quan & Buổi 1)."""
    f = Fig("ex-6cap", 720, 240, "Sáu cấp độ ứng dụng AI dành cho Giám đốc công ty cho thuê văn phòng")
    steps = [
        ("Buổi 1", "Assistant", "Word, Excel", "box"),
        ("Buổi 2", "Extractor", "Bóc tách, soát lỗi", "r-brand"),
        ("Buổi 3", "Analyst", "KPI, kịch bản", "r-brand"),
        ("Buổi 4", "Knowledge", "Tri thức, bảo mật", "r-acc"),
        ("Buổi 5", "Automation", "Tự động quy trình", "r-brand"),
        ("Buổi 6", "Application", "Web App nội bộ", "r-ok"),
    ]
    w, step, base, h0, dh = 110, 118, 194, 68, 22
    for i, (tag, title, sub, cls) in enumerate(steps):
        x, h = 8 + i * step, h0 + i * dh
        y = base - h
        f.rect(x, y, w, h, cls)
        f.text(x + w / 2, y + 18, tag, "f-mut", 11)
        f.text(x + w / 2, y + 38, title, "", 12.5, bold=True)
        f.text(x + w / 2, y + 55, sub, "", 10.5)
    f.arrow(10, 212, 708, 212, "brand")
    f.text(360, 230, "Dự án xuyên suốt: Dữ liệu An Phát Office đi qua cả 6 buổi từ bảng Excel đến Web App quản trị", "f-mut", 11.5)
    return f


def fig_boq_risks():
    """3 rủi ro khi bóc tách bảng khối lượng (BOQ) bằng AI và nguyên tắc kiểm chứng (Buổi 2)."""
    f = Fig("ex-boq-risk", 720, 206, "Ba rủi ro khi bóc tách bảng khối lượng BOQ bằng AI và cách kiểm soát")
    cols = [
        ("1. Sót / gộp dòng", "Bảng > 50 dòng bị AI rút gọn", "Ép đánh số STT gốc", "Dùng Python trích xuất", "r-bad"),
        ("2. Lệch cột PDF", "Ô gộp / scan mờ sai ĐVT, KL", "Trích nguồn trang/dòng", "Đối chiếu bản gốc", "r-acc"),
        ("3. AI cộng sai số", "LLM đoán chữ, không bấm máy", "AI chỉ bóc trường dữ liệu", "Excel tính lại & khớp tổng", "r-brand"),
    ]
    for i, (title, risk, fix1, fix2, cls) in enumerate(cols):
        x = 10 + i * 238
        f.box(x, 10, 224, 54, [title, risk], cls, 13)
        f.arrow(x + 112, 64, x + 112, 92, "brand")
        f.box(x, 94, 224, 56, ["Cách kiểm soát", fix1, fix2], "r-ok", 12)
    f.box(10, 166, 700, 32, ["Nguyên tắc vàng: AI đọc hiểu & chuẩn hóa — Excel/Code kiểm tra chéo phép nhân và tổng tiền"], "box", 12, bold=True)
    return f


def fig_4_cap_phan_tich():
    """Bốn cấp độ phân tích dữ liệu quản trị (Buổi 3)."""
    f = Fig("ex-4cap-pt", 720, 152, "Bốn cấp độ phân tích dữ liệu quản trị từ mô tả đến khuyến nghị")
    chevrons(f, [
        (["1. Descriptive", "Điều gì đã xảy ra?", "Lấp đầy Tòa C: 74%"], "box"),
        (["2. Diagnostic", "Tại sao xảy ra?", "Giá cao & trần cũ"], "r-acc"),
        (["3. Predictive", "Điều gì tiếp theo?", "HĐ hết hạn Q4"], "r-brand"),
        (["4. Prescriptive", "Nên làm gì?", "Cải tạo / giảm giá"], "r-ok"),
    ], 8, 18, 174, 86, 176, tip=14, size=12)
    f.text(360, 132, "Từ đọc báo cáo quá khứ sang mô phỏng kịch bản và hỗ trợ Giám đốc ra quyết định", "f-mut", 12)
    return f


def fig_4_cap_bao_mat():
    """Phân loại 4 cấp độ bảo mật dữ liệu khi sử dụng AI (Buổi 4)."""
    f = Fig("ex-4sec", 720, 218, "Bốn cấp độ bảo mật dữ liệu doanh nghiệp khi ứng dụng AI")
    levels = [
        ("Cấp 1 – Công khai", "Website, brochure, giá niêm yết", "Dùng AI công ty cho phép", "r-ok"),
        ("Cấp 2 – Nội bộ", "Quy trình, biểu mẫu, báo cáo chung", "Chỉ dùng tài khoản AI doanh nghiệp", "r-brand"),
        ("Cấp 3 – Dữ liệu mật", "Hợp đồng, dự toán, giá thầu, CCCD", "Phân quyền + ẩn danh trước khi gửi", "r-acc"),
        ("Cấp 4 – Đặc biệt hạn chế", "Mật khẩu, OTP, API Key, khóa bí mật", "TUYỆT ĐỐI không đưa vào chat AI", "r-bad"),
    ]
    for i, (lv, ex, rule, cls) in enumerate(levels):
        y = 10 + i * 50
        f.box(10, y, 185, 42, [lv], cls, 12.5)
        f.box(205, y, 255, 42, [ex], "box", 11.5, bold=False)
        f.arrow(462, y + 21, 488, y + 21, "mut")
        f.box(492, y, 218, 42, [rule], cls, 11.5)
    return f


def fig_auto_vs_ai():
    """Phân biệt Tự động hóa quy tắc thuần vs AI Automation vs AI Agent (Buổi 5)."""
    f = Fig("ex-auto-3", 720, 186, "Phân biệt ba mức độ tự động hóa trong doanh nghiệp")
    cols = [
        ("1. Quy tắc thuần", "If–Then / Công thức", "Đếm ngày hết hạn HĐ\nCộng tổng công nợ", "Nhanh, chính xác 100%\nKhông cần gọi AI", "r-ok"),
        ("2. AI Automation", "Workflow cố định + bước AI", "Nhận PDF báo giá → AI\nbóc tách → ghi Google Sheets", "Ổn định, có Audit Log\nKhuyên dùng cho SME", "r-brand"),
        ("3. AI Agent", "Tự lập kế hoạch & chọn tool", "Tự tra cứu nhiều nguồn\nvà điều phối tác vụ phức tạp", "Linh hoạt nhưng cần\nHuman-in-the-loop chặt", "r-acc"),
    ]
    for i, (title, sub, ex, note, cls) in enumerate(cols):
        x = 10 + i * 238
        f.box(x, 10, 224, 46, [title, sub], cls, 12.5)
        f.box(x, 64, 224, 52, ex.split("\n"), "box", 11.5, bold=False)
        f.box(x, 124, 224, 50, note.split("\n"), "box", 11.5, bold=False)
    return f


def fig_kien_truc_webapp():
    """Kiến trúc Web App Office Manager trên Google Apps Script (Buổi 6)."""
    f = Fig("ex-webapp", 720, 204, "Kiến trúc Office Manager Mini App không cần cài môi trường lập trình")
    f.box(16, 56, 175, 76, ["Giao diện Web App", "HTML · CSS · JavaScript", "Chạy trên trình duyệt"], "r-brand", 12)
    f.arrow(191, 94, 242, 94, "brand", "Gọi hàm")
    f.box(246, 46, 196, 96, ["Google Apps Script", "Xử lý nghiệp vụ", "Xác thực & Phân quyền", "Triển khai 1 cú bấm"], "r-ok", 12)
    f.arrow(442, 68, 504, 40, "brand")
    f.arrow(442, 94, 504, 94, "brand")
    f.arrow(442, 120, 504, 148, "acc", dash=True)
    f.box(508, 16, 196, 48, ["Google Sheets", "CSDL hợp đồng, công nợ"], "box", 12)
    f.box(508, 70, 196, 48, ["Google Drive", "Lưu PDF hợp đồng, báo giá"], "box", 12)
    f.box(508, 124, 196, 48, ["AI API (Mở rộng)", "Tóm tắt & phân tích tự động"], "r-acc", 12, dash=True)
    f.text(360, 194, "Phiên bản đầu tiên (MVP) chỉ cần Web App + Apps Script + Sheets; doanh nghiệp M365 thay bằng Power Apps + SharePoint", "f-mut", 11)
    return f
