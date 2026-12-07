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


def fig_ai_hoat_dong():
    """Cơ chế hoạt động của LLM: Kiến thức huấn luyện + Context Window + Temperature → Dự đoán token."""
    f = Fig("ex-llm-core", 720, 224, "Cơ chế hoạt động cốt lõi của AI tạo sinh (LLM)")
    f.box(10, 14, 196, 62, ["1. Kiến thức huấn luyện", "(Pre-training)", "Đóng băng đến mốc cắt"], "box", 12)
    f.box(10, 96, 196, 68, ["2. Cửa sổ ngữ cảnh", "(Context Window)", "Tài liệu + Prompt hiện tại"], "r-brand", 12)
    f.arrow(206, 45, 260, 82, "mut")
    f.arrow(206, 130, 260, 102, "brand")
    f.box(264, 48, 198, 92, ["3. Bộ dự đoán Token", "Tính xác suất chữ kế tiếp", "Temperature 0,1 = ổn định", "Temperature 0,8 = sáng tạo"], "r-acc", 12)
    f.arrow(462, 94, 514, 94, "brand", "Từng token")
    f.box(518, 36, 192, 52, ["Có đủ ngữ cảnh", "Trả lời sát & có nguồn"], "r-ok", 12)
    f.box(518, 104, 192, 52, ["Thiếu ngữ cảnh nội bộ", "Dễ đoán bừa (Ảo giác)"], "r-bad", 12)
    f.box(10, 180, 700, 32, ["Lưu ý 'Lost in the Middle': dán 80 trang vào 1 ô chat, AI nhớ tốt đầu & cuối nhưng dễ sót điều khoản nằm giữa"], "box", 11.5, bold=True)
    return f


def fig_dieu_khien_ai():
    """Hệ phân cấp điều khiển AI 3 tầng và khung 6 thành phần câu lệnh."""
    f = Fig("ex-ctrl-3", 720, 212, "Ba tầng điều khiển AI và nguyên tắc ưu tiên chống thao túng")
    f.box(14, 12, 220, 52, ["Tầng 1 – System Prompt", "Luật nền, vai trò, giới hạn cấm"], "r-brand", 12)
    f.box(14, 76, 220, 52, ["Tầng 2 – User Prompt", "Nhiệm vụ, bảng đầu ra, ví dụ mẫu"], "r-ok", 12)
    f.box(14, 140, 220, 52, ["Tầng 3 – Dữ liệu đính kèm", "PDF báo giá, email (không tin tuyệt đối)"], "r-acc", 12)
    f.arrow(234, 38, 286, 38, "brand")
    f.arrow(234, 102, 286, 102, "ok")
    f.arrow(234, 166, 286, 166, "acc")
    f.box(290, 12, 416, 180, [
        "Khung điều khiển 6 thành phần cho Giám đốc",
        "1. Vai trò (Role) — Kỹ sư dự toán / Kiểm soát nội bộ",
        "2. Ngữ cảnh (Context) — Chính sách An Phát, HSMT, mục tiêu",
        "3. Nhiệm vụ từng bước (Chain-of-Thought) — Không gộp tắt",
        "4. Định dạng đầu ra (Structured Output) — Bảng cột / JSON",
        "5. Ví dụ mẫu (Few-shot) — 2–3 mẫu phân loại chuẩn",
        "6. Ràng buộc & Lối thoát — Cấm suy diễn; ghi 'Chưa xác minh'",
    ], "box", 11.5, bold=True, sub=0.4)
    return f


def fig_7_cach_ket_noi():
    """Bản đồ 7 cách kết nối AI với công cụ làm việc trong doanh nghiệp."""
    f = Fig("ex-7conn", 720, 246, "Bảy cách kết nối AI với công cụ và dữ liệu doanh nghiệp từ dễ đến tự động")
    rows = [
        ("1. Chat UI (Tải tệp)", "Tải PDF/Excel thủ công lên ChatGPT, Claude", "Buổi 1–2", "box"),
        ("2. Add-in Văn phòng", "AI chạy ngay trong Word, Excel, Copilot", "Buổi 1", "box"),
        ("3. Kho tri thức (RAG)", "NotebookLM / Project nối Sổ tay & quy trình", "Buổi 4", "r-brand"),
        ("4. Code Interpreter", "AI tự viết & chạy Python trên CSV/BOQ lớn", "Buổi 2–3", "r-brand"),
        ("5. API & Automation", "n8n / Make / Power Automate + OpenAI API", "Buổi 5", "r-acc"),
        ("6. Tool Use & MCP", "AI chủ động đọc Sheets, Drive, Email qua MCP", "Buổi 5", "r-acc"),
        ("7. Web App nội bộ", "Vibe Coding dựng Apps Script + Sheets/Drive", "Buổi 6", "r-ok"),
    ]
    for i, (name, desc, buoi, cls) in enumerate(rows):
        y = 8 + i * 33
        f.box(10, y, 188, 27, [name], cls, 11.5)
        f.box(206, y, 404, 27, [desc], "box", 11, bold=False)
        f.box(618, y, 92, 27, [buoi], cls, 11)
    return f


def fig_rag_ben_trong():
    """Giải phẫu cơ chế RAG (Chunking → Embedding → Hybrid Search → Context + Nguồn)."""
    f = Fig("ex-rag-inside", 720, 178, "Cơ chế bên trong của RAG: vì sao Trợ lý AI trả lời đúng Sổ tay nội bộ")
    chevrons(f, [
        (["1. Chunking", "Cắt Sổ tay theo", "từng mục ##"], "box"),
        (["2. Embedding", "Đổi từng đoạn", "thành vector số"], "r-brand"),
        (["3. Hybrid Search", "Tìm theo nghĩa", "+ từ khóa / mã"], "r-acc"),
        (["4. Generation", "LLM chỉ đọc đoạn", "tìm được + nguồn"], "r-ok"),
    ], 8, 18, 174, 96, 176, tip=14, size=11.5)
    f.box(10, 132, 700, 34, ["Khác với huấn luyện lại (Fine-tuning): khi chính sách cọc hay giá thuê đổi, chỉ cần cập nhật file trong Kho tri thức trong 1 phút"], "box", 11.5, bold=True)
    return f

