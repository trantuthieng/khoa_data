"""Sơ đồ SVG minh họa cho khóa AI for Executives – Bản chất & Năng lực ứng dụng AI.

Mỗi hàm trả về một Fig (tools/compact_lessons.py): khung 720 px, màu tự đổi theo giao diện sáng/tối.
"""
from compact_lessons import Fig, chevrons


def fig_lo_trinh_6_cap():
    """Sáu mảng năng lực cốt lõi của AI xuyên suốt 6 buổi dành cho Giám đốc."""
    f = Fig("ex-6cap", 720, 244, "Sáu mảng năng lực cốt lõi của AI xuyên suốt 6 buổi đào tạo dành cho Giám đốc")
    steps = [
        ("Buổi 1", "Bản chất AI", "LLM & Điều khiển", "box"),
        ("Buổi 2", "Đa phương thức", "Ảnh, PDF, Họp, Slide", "r-brand"),
        ("Buổi 3", "Nghiên cứu", "Deep Research & Data", "r-brand"),
        ("Buổi 4", "Tri thức & An toàn", "RAG & Bảo mật 4 cấp", "r-acc"),
        ("Buổi 5", "AI Agent", "API, MCP & Tự động", "r-brand"),
        ("Buổi 6", "Tạo phần mềm", "Vibe Coding & Chiến lược", "r-ok"),
    ]
    w, step, base, h0, dh = 110, 118, 196, 70, 22
    for i, (tag, title, sub, cls) in enumerate(steps):
        x, h = 8 + i * step, h0 + i * dh
        y = base - h
        f.rect(x, y, w, h, cls)
        f.text(x + w / 2, y + 18, tag, "f-mut", 11)
        f.text(x + w / 2, y + 38, title, "", 12, bold=True)
        f.text(x + w / 2, y + 56, sub, "", 10)
    f.arrow(10, 214, 708, 214, "brand")
    f.text(360, 232, "Trọng tâm là năng lực AI — mỗi mảng minh họa bằng các ví dụ độc lập về những gì AI làm được", "f-mut", 11.5)
    return f


def fig_ai_hoat_dong():
    """Cơ chế hoạt động của LLM: Kiến thức huấn luyện + Context Window + Temperature → Dự đoán token."""
    f = Fig("ex-llm-core", 720, 224, "Cơ chế hoạt động cốt lõi của AI tạo sinh (LLM)")
    f.box(10, 14, 196, 62, ["1. Kiến thức huấn luyện", "(Pre-training)", "Đóng băng đến mốc cắt"], "box", 12)
    f.box(10, 96, 196, 68, ["2. Cửa sổ ngữ cảnh", "(Context Window)", "Tài liệu + Câu lệnh hiện tại"], "r-brand", 12)
    f.arrow(206, 45, 260, 82, "mut")
    f.arrow(206, 130, 260, 102, "brand")
    f.box(264, 48, 198, 92, ["3. Bộ dự đoán Token", "Tính xác suất mảnh chữ tiếp", "Temperature 0,1 = ổn định", "Temperature 0,8 = sáng tạo"], "r-acc", 12)
    f.arrow(462, 94, 514, 94, "brand", "Từng token")
    f.box(518, 36, 192, 52, ["Có đủ ngữ cảnh", "Trả lời sát & có nguồn"], "r-ok", 12)
    f.box(518, 104, 192, 52, ["Thiếu ngữ cảnh riêng", "Dễ đoán bừa (Ảo giác)"], "r-bad", 12)
    f.box(10, 180, 700, 32, ["Hiệu ứng 'Lost in the Middle': nhồi hồ sơ dài cả trăm trang vào 1 ô chat, AI dễ sót chi tiết nằm ở giữa"], "box", 11.5, bold=True)
    return f


def fig_dieu_khien_ai():
    """Hệ phân cấp điều khiển AI 3 tầng và khung 6 thành phần giao việc."""
    f = Fig("ex-ctrl-3", 720, 212, "Ba tầng điều khiển AI và khung giao việc 6 thành phần")
    f.box(14, 12, 220, 52, ["Tầng 1 – System Prompt", "Luật nền, vai trò, ranh giới cấm"], "r-brand", 12)
    f.box(14, 76, 220, 52, ["Tầng 2 – User Prompt", "Mục tiêu, định dạng, ví dụ mẫu"], "r-ok", 12)
    f.box(14, 140, 220, 52, ["Tầng 3 – Dữ liệu đầu vào", "Tệp, ảnh, email (chỉ để xử lý)"], "r-acc", 12)
    f.arrow(234, 38, 286, 38, "brand")
    f.arrow(234, 102, 286, 102, "ok")
    f.arrow(234, 166, 286, 166, "acc")
    f.box(290, 12, 416, 180, [
        "Khung giao việc 6 thành phần cho AI",
        "1. Vai trò (Role) — Định vị góc nhìn chuyên môn của AI",
        "2. Bối cảnh (Context) — Mục đích, đối tượng nhận kết quả",
        "3. Nhiệm vụ từng bước (Chain-of-Thought) — Không nhảy cóc",
        "4. Định dạng đầu ra (Structured Output) — Bảng / JSON",
        "5. Ví dụ mẫu (Few-shot) — 2–3 cặp mẫu khóa chặt chuẩn",
        "6. Ràng buộc & Lối thoát — Cấm bịa; thiếu ghi 'Chưa rõ'",
    ], "box", 11.5, bold=True, sub=0.4)
    return f


def fig_7_cach_ket_noi():
    """Bản đồ 7 tầng kết nối AI với công việc và hệ thống doanh nghiệp."""
    f = Fig("ex-7conn", 720, 246, "Bảy tầng kết nối AI với công việc từ giao tiếp thủ công đến tự động hóa và tạo ứng dụng")
    rows = [
        ("1. Giao diện Chat", "Hỏi đáp trực tiếp, tải PDF/ảnh/ghi âm lên ChatGPT, Claude, Gemini", "Buổi 1–2", "box"),
        ("2. Nhúng văn phòng", "AI chạy trong Word, Excel, PowerPoint, Google Workspace", "Buổi 1–2", "box"),
        ("3. Research & Python", "Deep Research duyệt web đa nguồn; Code Interpreter chạy Python", "Buổi 3", "r-brand"),
        ("4. Kho tri thức (RAG)", "NotebookLM / Projects / Custom GPT nối tài liệu riêng có nguồn", "Buổi 4", "r-brand"),
        ("5. API & Automation", "Webhook / Schedule gọi AI qua API đẩy kết quả về phần mềm", "Buổi 5", "r-acc"),
        ("6. MCP & AI Agent", "AI tự chọn & gọi nhiều công cụ (Sheets, Drive, Mail) có rào chắn", "Buổi 5", "r-acc"),
        ("7. Vibe Coding", "AI viết mã dựng công cụ tính toán, Dashboard, Mini App nội bộ", "Buổi 6", "r-ok"),
    ]
    for i, (name, desc, buoi, cls) in enumerate(rows):
        y = 8 + i * 33
        f.box(10, y, 178, 27, [name], cls, 11.5)
        f.box(196, y, 414, 27, [desc], "box", 11, bold=False)
        f.box(618, y, 92, 27, [buoi], cls, 11)
    return f


def fig_da_phuong_thuc():
    """Buổi 2: AI Đa phương thức (Vision, Audio, Document) và 3 vai trò xử lý."""
    f = Fig("ex-multimodal", 720, 214, "AI Đa phương thức: tiếp nhận nhiều định dạng đầu vào và thực hiện ba nhóm vai trò")
    f.box(10, 12, 186, 36, ["Ảnh chụp & PDF scan"], "box", 11.5)
    f.box(10, 56, 186, 36, ["Hợp đồng, báo giá dài"], "box", 11.5)
    f.box(10, 100, 186, 36, ["Ghi âm cuộc họp (Audio)"], "box", 11.5)
    f.box(10, 144, 186, 36, ["Ý tưởng hình ảnh / Slide"], "box", 11.5)
    for y in (30, 74, 118, 162):
        f.arrow(196, y, 250, 96, "brand")
    f.box(254, 48, 170, 96, ["AI Đa phương thức", "(Multimodal Model)", "Hiểu đồng thời chữ,", "ảnh, bảng & âm thanh"], "r-brand", 12)
    f.arrow(424, 72, 478, 38, "ok")
    f.arrow(424, 96, 478, 96, "brand")
    f.arrow(424, 120, 478, 154, "acc")
    f.box(482, 14, 228, 48, ["1. Extractor (Bóc tách)", "Chuyển sang bảng / JSON chuẩn"], "r-ok", 11.5)
    f.box(482, 72, 228, 48, ["2. Reviewer (Đối chiếu)", "Soi khác biệt, rủi ro theo Rubric"], "r-brand", 11.5)
    f.box(482, 130, 228, 48, ["3. Generator (Sáng tạo)", "Soạn văn bản, slide, ảnh minh họa"], "r-acc", 11.5)
    f.text(360, 202, "Nguyên tắc tách vai: AI đọc hiểu & chuẩn hóa — Excel/Python kiểm số học — Con người đối chiếu gốc", "f-mut", 11)
    return f


def fig_4_cap_phan_tich():
    """Buổi 3: Bốn cấp độ phân tích dữ liệu quản trị từ mô tả đến khuyến nghị."""
    f = Fig("ex-4cap-pt", 720, 156, "Bốn cấp độ phân tích dữ liệu với AI từ mô tả quá khứ đến mô phỏng quyết định")
    chevrons(f, [
        (["1. Descriptive", "Điều gì đã xảy ra?", "Tổng hợp KPI, biểu đồ"], "box"),
        (["2. Diagnostic", "Tại sao xảy ra?", "Tìm nguyên nhân, bất thường"], "r-acc"),
        (["3. Predictive", "Điều gì tiếp theo?", "3 kịch bản + giả định"], "r-brand"),
        (["4. Prescriptive", "Nên chọn gì?", "Mô phỏng điểm hòa vốn"], "r-ok"),
    ], 8, 18, 174, 86, 176, tip=14, size=11.5)
    f.text(360, 136, "Kết hợp Deep Research (dữ liệu ngoài) + Python Sandbox (tính toán chính xác) để AI hỗ trợ ra quyết định", "f-mut", 11.5)
    return f


def fig_rag_ben_trong():
    """Buổi 4: Giải phẫu cơ chế RAG (Chunking → Embedding → Hybrid Search → Generation + Nguồn)."""
    f = Fig("ex-rag-inside", 720, 178, "Cơ chế bên trong của RAG: cách AI trả lời dựa trên tài liệu nội bộ và trích nguồn")
    chevrons(f, [
        (["1. Chunking", "Cắt tài liệu thành", "từng đoạn rõ mục"], "box"),
        (["2. Embedding", "Mã hóa đoạn văn", "thành vector nghĩa"], "r-brand"),
        (["3. Hybrid Search", "Tìm theo nghĩa", "+ từ khóa / mã"], "r-acc"),
        (["4. Generation", "LLM chỉ đọc đoạn", "trích + dẫn nguồn"], "r-ok"),
    ], 8, 18, 174, 96, 176, tip=14, size=11.5)
    f.box(10, 132, 700, 34, ["Vì sao chọn RAG thay vì Fine-tuning: cập nhật tài liệu mới trong 1 phút, trích nguồn rõ ràng, chi phí thấp"], "box", 11.5, bold=True)
    return f


def fig_4_cap_bao_mat():
    """Buổi 4: Phân loại 4 cấp độ bảo mật dữ liệu khi sử dụng AI."""
    f = Fig("ex-4sec", 720, 218, "Bốn cấp độ bảo mật dữ liệu doanh nghiệp khi sử dụng công cụ AI")
    levels = [
        ("Cấp 1 – Công khai", "Website, brochure, bảng giá niêm yết", "Dùng công cụ AI được phép", "r-ok"),
        ("Cấp 2 – Nội bộ", "Quy trình, biểu mẫu, sổ tay vận hành", "Chỉ dùng tài khoản AI doanh nghiệp", "r-brand"),
        ("Cấp 3 – Dữ liệu mật", "Hợp đồng, giá sàn, dự toán, CCCD/PII", "Phân quyền + ẩn danh trước khi gửi", "r-acc"),
        ("Cấp 4 – Cấm tuyệt đối", "Mật khẩu, OTP, API Key, khóa bí mật", "KHÔNG BAO GIỜ đưa vào chat AI", "r-bad"),
    ]
    for i, (lv, ex, rule, cls) in enumerate(levels):
        y = 10 + i * 50
        f.box(10, y, 185, 42, [lv], cls, 12.5)
        f.box(205, y, 255, 42, [ex], "box", 11.5, bold=False)
        f.arrow(462, y + 21, 488, y + 21, "mut")
        f.box(492, y, 218, 42, [rule], cls, 11.5)
    return f


def fig_auto_vs_ai():
    """Buổi 5: Phân biệt Tự động hóa quy tắc thuần vs AI Automation vs AI Agent."""
    f = Fig("ex-auto-3", 720, 188, "Phân biệt ba cấp độ tự động hóa khi kết nối AI vào phần mềm")
    cols = [
        ("1. Quy tắc thuần", "If–Then / Công thức", "Cộng tổng, đếm ngày,\nlọc điều kiện cố định", "Chính xác 100%, tức thì\nKhông cần gọi AI", "r-ok"),
        ("2. AI Automation", "Workflow cố định + AI", "Nhận file/email → AI đọc\n& trích xuất → ghi bảng", "Ổn định, có Audit Log\nPhù hợp đa số doanh nghiệp", "r-brand"),
        ("3. AI Agent", "Tự chọn công cụ (MCP)", "Tự lập kế hoạch, tra nhiều\nnguồn & lặp đến khi xong", "Linh hoạt cao — bắt buộc\nphân quyền & người duyệt", "r-acc"),
    ]
    for i, (title, sub, ex, note, cls) in enumerate(cols):
        x = 10 + i * 238
        f.box(x, 10, 224, 46, [title, sub], cls, 12.5)
        f.box(x, 64, 224, 52, ex.split("\n"), "box", 11.5, bold=False)
        f.box(x, 124, 224, 50, note.split("\n"), "box", 11.5, bold=False)
    return f


def fig_kien_truc_webapp():
    """Buổi 6: Kiến trúc Vibe Coding – phân biệt Build-time AI và Run-time AI."""
    f = Fig("ex-webapp", 720, 206, "Kiến trúc công cụ / Mini App tạo bằng Vibe Coding (Build-time AI vs Run-time AI)")
    f.box(14, 54, 176, 76, ["Giao diện Web App", "HTML · CSS · JavaScript", "(AI sinh mã Build-time)"], "r-brand", 11.5)
    f.arrow(190, 92, 240, 92, "brand", "Gọi hàm")
    f.box(244, 44, 198, 96, ["Xử lý & Phân quyền", "Apps Script / Power Apps", "Xác thực đăng nhập", "Chạy quy tắc thuần 0đ API"], "r-ok", 11.5)
    f.arrow(442, 66, 504, 38, "brand")
    f.arrow(442, 92, 504, 92, "brand")
    f.arrow(442, 118, 504, 146, "acc", dash=True)
    f.box(508, 14, 198, 48, ["Cơ sở dữ liệu", "Google Sheets / SharePoint"], "box", 11.5)
    f.box(508, 68, 198, 48, ["Kho tệp đính kèm", "Google Drive / OneDrive"], "box", 11.5)
    f.box(508, 122, 198, 48, ["AI API (Run-time tùy chọn)", "Chỉ gọi khi cần tóm tắt/đọc"], "r-acc", 11.5, dash=True)
    f.text(360, 194, "Vibe Coding giúp biến mô tả bằng lời thành bản mẫu chạy thử trong vài giờ — luôn kiểm thử phân quyền trước khi dùng thật", "f-mut", 10.8)
    return f


def fig_vong_doi_llm():
    """Buổi 1: Ba giai đoạn huấn luyện tạo nên một mô hình AI tạo sinh hiện đại."""
    f = Fig("ex-llm-train", 720, 186, "Ba giai đoạn huấn luyện tạo nên một mô hình AI tạo sinh (Pre-training → SFT → RLHF & Reasoning)")
    chevrons(f, [
        (["1. Pre-training", "Đọc hàng nghìn tỷ", "token web & sách", "→ Nắm ngôn ngữ"], "box"),
        (["2. SFT (Tinh chỉnh)", "Học cặp hỏi–đáp", "của chuyên gia", "→ Biết làm trợ lý"], "r-brand"),
        (["3. RLHF & Reasoning", "Học phản hồi người", "& tự lập luận nháp", "→ An toàn, sâu hơn"], "r-ok"),
    ], 10, 16, 232, 114, 236, tip=16, size=11.5)
    f.box(10, 144, 700, 32, ["Kiến thức của 3 giai đoạn trên đóng băng tại mốc huấn luyện — dữ liệu riêng của công ty chỉ đi vào qua Prompt, RAG hoặc Tool"], "box", 11, bold=True)
    return f


def fig_kien_truc_agent():
    """Buổi 5: Kiến trúc 4 thành phần của AI Agent và vòng lặp ReAct kết nối MCP."""
    f = Fig("ex-agent-arch", 720, 214, "Kiến trúc 4 thành phần của một AI Agent (Brain · Memory · Planning Loop · Tools/MCP)")
    f.box(14, 16, 178, 56, ["1. Bộ nhớ (Memory)", "Ngữ cảnh phiên + Lịch sử"], "box", 11.5)
    f.box(14, 124, 178, 56, ["2. Rào chắn (Guardrails)", "Max Iterations · Read-only"], "r-bad", 11.5)
    f.arrow(192, 44, 246, 86, "mut")
    f.arrow(192, 152, 246, 114, "bad")
    f.box(250, 44, 212, 108, ["3. Bộ não & Vòng lặp ReAct", "Reason (Lập kế hoạch)", "→ Act (Gọi công cụ)", "→ Observe (Đọc kết quả)", "→ Tự sửa đến khi xong"], "r-brand", 11.5)
    f.arrow(462, 98, 514, 98, "brand", "MCP")
    f.box(518, 22, 188, 44, ["4a. Công cụ đọc dữ liệu", "Sheets · Drive · Database"], "r-ok", 11)
    f.box(518, 76, 188, 44, ["4b. Công cụ tìm kiếm", "Web Search · Kho RAG"], "r-acc", 11)
    f.box(518, 130, 188, 44, ["4c. Hành động ra ngoài", "Tạo nháp Email (Chờ duyệt)"], "box", 11)
    f.text(360, 202, "MCP chuẩn hóa kết nối M + N (như cổng USB-C), nhưng Agent luôn cần giới hạn số vòng lặp và chốt duyệt của con người", "f-mut", 11)
    return f

