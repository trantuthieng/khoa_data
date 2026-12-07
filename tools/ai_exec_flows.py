"""Mô hình động dạng sơ đồ khối (FlowDemo) cho khóa AI for Executives.

Dùng chung cấu trúc spec với tools/ai_agent_flows.py và component app/static/flowdemo.js.
"""
from ai_agent_flows import C, E, N, S, spec


def fl_boc_tach_boq():
    """Buổi 2: Quy trình bóc tách báo giá công trình & kiểm tra 2 lớp (Bid Leveling)."""
    nodes = [
        N("in", 10, 32, 130, 68, ["Báo giá PDF", "Minh Quân &", "Hưng Thịnh"]),
        N("ai1", 174, 32, 135, 68, ["AI 1 – Extractor", "Bóc tách BOQ", "ra bảng chuẩn"], "brand"),
        N("chk", 344, 32, 135, 68, ["Excel / Python", "Kiểm tra nhân", "& cộng tổng"], "acc"),
        N("ai2", 514, 32, 135, 68, ["AI 2 – Reviewer", "So sánh ngang", "tìm bẫy thiếu"], "brand"),
        N("ceo", 514, 146, 135, 62, ["Giám đốc duyệt", "Hỏi làm rõ", "trước thương thảo"], "ok"),
        N("orig", 174, 146, 260, 62, ["Đối chiếu tài liệu gốc", "Kiểm tra số trang, dòng nguồn", "và yêu cầu HSMT"]),
    ]
    edges = [
        E("e1", "in", "ai1"),
        E("e2", "ai1", "chk"),
        E("e3", "chk", "ai2"),
        E("e4", "ai2", "orig", d="M581,100 V124 H304 V146", lb="trích nguồn trang/dòng"),
        E("e5", "orig", "ceo"),
    ]
    s1 = C(
        "Phát hiện lỗi nhân dòng (Minh Quân)",
        "Minh Quân ghi tổng 555,8 triệu chưa VAT — nhìn rất đầy đủ, nhưng kiểm tra phép tính mới lộ sai số 10 triệu.",
        [
            S("Nhận báo giá", "Nạp báo giá Minh Quân & HSMT Tầng 5", "Đầu vào gồm 8 hạng mục cải tạo Tầng 5 (300 m²).", on=["in"]),
            S("Bóc tách chuẩn", "AI 1 tách đủ 8 dòng ra bảng CSV/Excel", "Mỗi dòng giữ nguyên STT, ĐVT, KL, Đơn giá, Thành tiền và dòng gốc.",
              on=["ai1"], go=["e1"], msg="8 hạng mục", code="Dòng 4: Sàn thảm | 260 m2 | 420.000 | Ghi: 119.200.000"),
            S("Kiểm tra số học", "Excel/Python phát hiện dòng #4 sai 10 triệu!",
              "260 × 420.000 = 109.200.000 đ, nhưng nhà thầu ghi 119.200.000 đ. Tổng đúng trước VAT là 545,8 triệu.",
              on=["chk"], go=["e2"], msg="Lệch +10.000.000 đ", tone={"chk": "bad"}, tag={"chk": "Sai phép nhân!"}),
            S("Soát bẫy loại trừ", "AI 2 phát hiện 3 khoản chưa gồm trong giá",
              "Chưa VAT 10% (+54,58 tr), chưa vận chuyển phế thải (+15 tr), chưa phụ phí thi công ngoài giờ (+15% nhân công).",
              on=["ai2"], go=["e3"], msg="3 ngoại lệ", tone={"ai2": "acc"}),
            S("Đối chiếu gốc", "Kiểm tra lại mục Điều kiện thương mại & HSMT",
              "HSMT bắt buộc khoan cắt ngoài giờ hành chính → phụ phí ngoài giờ chắc chắn phát sinh nếu không chốt trọn gói.",
              on=["orig"], go=["e4"], msg="Khớp trang 1"),
            S("Quyết định", "Giám đốc gửi 3 yêu cầu làm rõ cho Minh Quân",
              "Sửa lỗi cộng 10 triệu, báo trọn gói VAT + phế thải + thi công ngoài giờ trước khi chốt hợp đồng.",
              on=["ceo"], go=["e5"], msg="Đủ căn cứ đàm phán", tone={"ceo": "ok"}),
        ],
    )
    s2 = C(
        "Vạch trần báo giá 'rẻ ảo' (Hưng Thịnh)",
        "Hưng Thịnh ghi tổng 462 triệu đã gồm VAT — trông rẻ hơn Minh Quân gần 140 triệu, nhưng thực tế lại không hề rẻ.",
        [
            S("Nhận báo giá", "Nạp báo giá Hưng Thịnh kèm HSMT 8 hạng mục", "Bảng giá Hưng Thịnh chỉ có 7 dòng.", on=["in"]),
            S("Bóc tách chuẩn", "AI 1 tách 7 hạng mục & ghi nhận ĐVT khác biệt",
              "Hạng mục 1 đổi sang '1 gói' thay vì '300 m²'; không ghi hãng khung vách thạch cao và loại đế thảm.",
              on=["ai1"], go=["e1"], msg="7/8 hạng mục"),
            S("Kiểm tra số học", "Phép cộng 420 tr + 10% VAT = 462 tr là đúng",
              "Không có lỗi cộng trừ, nhưng số dòng chỉ là 7 thay vì 8 mục bắt buộc của HSMT.",
              on=["chk"], go=["e2"], msg="462 tr (đủ phép tính)", tone={"chk": "ok"}),
            S("So sánh ngang", "AI 2 phát hiện 2 thiếu sót lớn & 2 điểm trượt HSMT",
              "Thiếu hẳn Trần thạch cao 300 m² (~85,8 tr sau VAT) & Nghiệm thu PCCC (~38,5 tr sau VAT) → Tổng quy đổi lên 586,3 triệu! Bảo hành chỉ 6 tháng (HSMT đòi 12), tiến độ 35 ngày (HSMT đòi ≤ 30).",
              on=["ai2"], go=["e3"], msg="Giá thật: 586,3 tr", tone={"ai2": "bad"}, tag={"ai2": "Rẻ ảo + Trượt HSMT"}),
            S("Đối chiếu gốc", "Xác minh tại phần Ghi chú của Hưng Thịnh",
              "Đúng như AI trích dẫn: nhà thầu tự ghi 'đề xuất giữ nguyên trần cũ' và 'không bao gồm thủ tục nghiệm thu PCCC'.",
              on=["orig"], go=["e4"], msg="Khớp ghi chú"),
            S("Quyết định", "Giám đốc loại rủi ro phát sinh ngay từ vòng sơ tuyển",
              "Không ký theo con số bề nổi 462 triệu; yêu cầu bổ sung đủ phạm vi HSMT, bảo hành 12 tháng, tiến độ 30 ngày mới xét tiếp.",
              on=["ceo"], go=["e5"], msg="Tránh bẫy +124 tr", tone={"ceo": "ok"}),
        ],
    )
    return spec("Quy trình bóc tách & kiểm chứng báo giá công trình 2 lớp", 670, 224, nodes, edges, [s1, s2])


def fl_tro_ly_tri_thuc():
    """Buổi 4: Trợ lý AI nội bộ (RAG) & kiểm soát bảo mật dữ liệu."""
    nodes = [
        N("q", 10, 44, 130, 68, ["Câu hỏi nhân sự", "Kinh doanh /", "Vận hành"]),
        N("sec", 174, 44, 135, 68, ["Kiểm tra quyền", "& Phân cấp", "bảo mật"], "acc"),
        N("rag", 344, 44, 135, 68, ["Tìm Kho tri thức", "Sổ tay An Phát", "(AP-CS-2026-01)"], "brand"),
        N("ans", 514, 44, 140, 68, ["Trợ lý AI trả lời", "Bám tài liệu", "+ Trích dẫn nguồn"], "ok"),
    ]
    edges = [E("e1", "q", "sec"), E("e2", "sec", "rag"), E("e3", "rag", "ans")]
    s1 = C(
        "Hỏi đúng phạm vi (Thẩm quyền giảm giá)",
        "Nhân viên kinh doanh hỏi mức giảm giá tối đa khi khách thuê 200 m² trong 24 tháng.",
        [
            S("Nhận câu hỏi", "Nhân viên kinh doanh hỏi về khung giảm giá", "Câu hỏi: 'Tôi có thể giảm ngay 5% cho khách thuê 200 m² trong 2 năm không?'", on=["q"]),
            S("Kiểm tra bảo mật", "Không chứa CCCD/mật khẩu; thuộc quyền đọc Cấp 2", "Tài khoản nội bộ được phép truy vấn Sổ tay chính sách.", on=["sec"], go=["e1"], msg="Hợp lệ (Cấp 2)", tone={"sec": "ok"}),
            S("Truy xuất tài liệu", "Tìm đúng Mục 2 – Thẩm quyền giảm giá thuê", "Kéo nguyên đoạn Mục 2 kèm điều kiện của 3 cấp: Nhân viên (0%), Trưởng phòng (≤3%), Giám đốc (>3%).",
              on=["rag"], go=["e2"], msg="Mục 2 · AP-CS-2026-01"),
            S("Trả lời có nguồn", "Trợ lý trả lời dứt khoát và trích dẫn nguồn",
              "Không được tự giảm 5%. Nhân viên kinh doanh không tự giảm giá; Trưởng phòng duyệt tối đa 3%; mức giảm 5% bắt buộc trình Giám đốc duyệt. (Nguồn: AP-CS-2026-01, Mục 2).",
              on=["ans"], go=["e3"], msg="Có nguồn rõ ràng", tone={"ans": "ok"}),
        ],
    )
    s2 = C(
        "Câu hỏi ngoài tài liệu (Chống bịa quy định)",
        "Nhân viên hỏi chính sách gửi xe máy miễn phí cho khách thuê mới — nội dung chưa có trong Sổ tay.",
        [
            S("Nhận câu hỏi", "Hỏi về số suất gửi xe miễn phí", "Câu hỏi: 'Khách thuê 150 m² được miễn phí mấy suất gửi xe máy?'", on=["q"]),
            S("Kiểm tra bảo mật", "Dữ liệu Cấp 2 hợp lệ", "Chuyển sang bước tìm tài liệu nội bộ.", on=["sec"], go=["e1"], msg="Hợp lệ"),
            S("Truy xuất tài liệu", "Không tìm thấy điều khoản gửi xe trong Sổ tay", "5 mục trong Sổ tay chỉ quy định cọc, giảm giá, chấm dứt, MEP và công nợ.",
              on=["rag"], go=["e2"], msg="Không có bằng chứng", tone={"rag": "acc"}),
            S("Báo thiếu trung thực", "Trợ lý từ chối suy diễn và chỉ đầu mối xác nhận",
              "'Sổ tay chính sách hiện có (AP-CS-2026-01) chưa quy định hạn mức gửi xe miễn phí. Vui lòng liên hệ Ban quản lý tòa nhà hoặc Giám đốc để xác nhận.'",
              on=["ans"], go=["e3"], msg="Không bịa quy định", tone={"ans": "ok"}),
        ],
    )
    return spec("Luồng hoạt động của Trợ lý AI nội bộ dựa trên Kho tri thức có phân quyền", 668, 152, nodes, edges, [s1, s2])


def fl_tu_dong_bao_gia():
    """Buổi 5: Tự động bóc tách báo giá PDF / cảnh báo công nợ hằng sáng."""
    nodes = [
        N("trig", 10, 34, 128, 68, ["Trigger", "File PDF mới /", "Lịch 08:00 sáng"]),
        N("ai", 172, 34, 134, 68, ["AI Extraction", "Bóc tách hoặc", "tóm tắt vấn đề"], "brand"),
        N("rule", 340, 34, 134, 68, ["Rule & Sheet", "Ghi Sheets, kiểm", "phép tính & hạn"], "acc"),
        N("hitl", 508, 34, 146, 68, ["Human-in-the-loop", "Cảnh báo & chờ", "Giám đốc duyệt"], "ok"),
    ]
    edges = [E("e1", "trig", "ai"), E("e2", "ai", "rule"), E("e3", "rule", "hitl")]
    s1 = C(
        "Tự động bóc tách báo giá PDF vào Google Sheets",
        "Nhà thầu gửi báo giá bảo trì điều hòa qua email → hệ thống tự bóc tách, đối chiếu đơn giá định mức và cảnh báo.",
        [
            S("Trigger", "Nhận email đính kèm báo giá PDF vào thư mục Drive", "Quy trình tự kích hoạt mà nhân viên không phải mở ChatGPT copy–paste.", on=["trig"]),
            S("AI bóc tách", "Gọi API trích xuất JSON chuẩn các trường báo giá", "Tách: Nhà thầu, Hạng mục, ĐVT, KL, Đơn giá, Thành tiền, VAT, Hiệu lực.",
              on=["ai"], go=["e1"], msg="JSON chuẩn 8 trường"),
            S("Kiểm tra bằng công thức", "Ghi dòng mới vào Google Sheets & so với đơn giá định mức",
              "Công thức Sheets tự tính lại Thành tiền và phát hiện đơn giá vệ sinh chiller cao hơn định mức 22%.",
              on=["rule"], go=["e2"], msg="Cảnh báo +22%", tone={"rule": "bad"}, tag={"rule": "Vượt định mức!"}),
            S("Trình Giám đốc", "Gửi tin nhắn tóm tắt + link dòng Sheets & Audit Log",
              "Hệ thống KHÔNG tự duyệt hay tự gửi phản hồi nhà thầu; Giám đốc xem cảnh báo rồi quyết định.",
              on=["hitl"], go=["e3"], msg="Chờ phê duyệt", tone={"hitl": "ok"}),
        ],
    )
    s2 = C(
        "Bản tin quản trị 08:00 sáng tự động",
        "Mỗi sáng 08:00 hệ thống tự quét bảng hợp đồng–công nợ và gửi tóm tắt ưu tiên cho Giám đốc.",
        [
            S("Lịch chạy (Schedule)", "Kích hoạt tự động lúc 08:00 thứ Hai–thứ Bảy", "Đọc file danh_sach_hop_dong_cong_no trên Google Sheets.", on=["trig"]),
            S("Lọc bằng quy tắc", "Code/công thức lọc chính xác 03 quá hạn & 05 sắp hết hạn",
              "Đếm ngày và cộng tổng 125 triệu bằng quy tắc thuần — chính xác 100%, không để AI tự cộng.",
              on=["rule"], go=["e1", "e2"], msg="3 quá hạn · 125 tr", tone={"rule": "acc"}),
            S("AI tóm tắt ưu tiên", "AI tổng hợp 3 đầu việc hành động ngắn gọn trong 5 dòng",
              "Đề xuất: Kế toán xác minh 125 tr; Kinh doanh chốt gia hạn HD001 & HD004; Kỹ thuật xử lý bảo trì quá hạn.",
              on=["ai"], go=["e2"], msg="Bản tin 5 dòng"),
            S("Gửi Giám đốc", "Gửi qua Email/Zalo/Slack lúc 08:00 kèm Audit Log",
              "Nếu lỗi đọc dữ liệu, Error Handling tự gửi cảnh báo kỹ thuật thay vì gửi báo cáo trống.",
              on=["hitl"], go=["e3"], msg="Sẵn sàng lúc 08:00", tone={"hitl": "ok"}),
        ],
    )
    return spec("Quy trình tự động hóa kết hợp Quy tắc thuần + AI + Human-in-the-loop", 668, 142, nodes, edges, [s1, s2])


def fl_llm_doan_chu():
    """Tổng quan & Buổi 1: Mô phỏng cơ chế LLM dự đoán token tiếp theo & nguồn gốc ảo giác."""
    nodes = [
        N("in", 10, 26, 220, 72, ["Câu đầu vào", "(Prompt + Ngữ cảnh)"]),
        N("llm", 268, 26, 140, 72, ["LLM", "Tính xác suất", "token kế tiếp"], "brand"),
        N("pick", 444, 26, 130, 72, ["Chọn token", "theo mức", "Temperature"]),
        N("end", 608, 26, 76, 72, ["Kết thúc", "hoàn thành", "câu trả lời"], "ok"),
    ]
    edges = [
        E("e1", "in", "llm"),
        E("e2", "llm", "pick"),
        E("e4", "pick", "end"),
        E("e3", "pick", "in", d="M509,98 V136 H120 V100", lb="nối chữ vừa chọn vào câu và dự đoán tiếp"),
    ]
    c1 = C(
        "Kiến thức phổ thông (AI đã học)",
        "Hỏi kiến thức luật/nghiệp vụ phổ biến mà mô hình đã đọc hàng triệu lần khi huấn luyện.",
        [
            S("Đọc câu", "Đưa câu hỏi vào Context Window", "Câu hỏi: 'Trong hợp đồng thuê văn phòng, chi phí hoàn trả mặt bằng tiếng Anh gọi là...'", on=["in"]),
            S("Tính xác suất", "Chấm điểm xác suất từng từ tiếp theo", "Thuật ngữ chuẩn trong ngành bất động sản thương mại có xác suất áp đảo.",
              on=["llm"], go=["e1"], msg="tính xác suất", code="reinstatement   88%\nrestoration      8%\nreturn fee       3%\n..."),
            S("Chọn từ", "Temperature thấp (0,1) → chọn từ xác suất cao nhất", "Chọn ngay 'reinstatement' một cách ổn định, lặp lại nhiều lần vẫn ra kết quả giống nhau.",
              on=["pick"], go=["e2"], msg="reinstatement · 88%", tag={"pick": "88%"}, tone={"pick": "ok"}),
            S("Hoàn thành", "Nối tiếp câu giải thích chính xác", "AI giải thích trôi chảy vì đây là kiến thức phổ thông có sẵn trong tập huấn luyện.",
              on=["end"], go=["e4"], msg="Trả lời đúng", tone={"end": "ok"}),
        ],
    )
    c2 = C(
        "Dữ liệu nội bộ bị thiếu → Ảo giác",
        "Hỏi một con số riêng của An Phát Office mà KHÔNG đính kèm tài liệu: 'Giá thuê sàn phòng C-501 tháng 11 là bao nhiêu?'",
        [
            S("Đọc câu", "Prompt không hề đính kèm bảng giá hay hợp đồng", "AI chỉ thấy tên phòng C-501 — không có bất kỳ dữ liệu nội bộ nào trong Context Window.", on=["in"]),
            S("Xác suất phân tán", "AI chưa từng thấy bảng giá của An Phát Office", "Mô hình không có con số thật nên chia xác suất đều cho vài mức giá phổ biến trên thị trường.",
              on=["llm"], go=["e1"], msg="không có dữ liệu!", code="320.000 đ/m²   19%\n380.000 đ/m²   17%\n450.000 đ/m²   15%\n290.000 đ/m²   12%"),
            S("Vẫn phải đoán 1 số", "Nếu không có luật cấm, LLM chọn bừa 1 con số", "Mô hình chọn '320.000 đ/m²' dù thực tế An Phát niêm yết 350.000 đ/m² và giá sàn nội bộ khác hoàn toàn!",
              on=["pick"], go=["e2"], msg="320.000 đ · 19%", tag={"pick": "BỊA SỐ!"}, tone={"pick": "bad"}),
            S("Viết trôi chảy nhưng sai", "Giọng văn tự tin che giấu sự bịa đặt (Hallucination)",
              "Bài học nền tảng: Muốn AI đúng dữ liệu công ty, BẮT BUỘC cấp tài liệu (Context/RAG) + đặt luật 'Thiếu dữ kiện thì ghi Chưa thể xác minh'.",
              on=["end"], go=["e4"], msg="Ảo giác!", tone={"end": "bad"}),
        ],
    )
    return spec("Cơ chế hoạt động của LLM: dự đoán token tiếp theo và vì sao sinh ảo giác", 696, 156, nodes, edges, [c1, c2])


def fl_api_mcp():
    """Buổi 5: Cách kết nối AI với phần mềm doanh nghiệp qua API và MCP (Function Calling)."""
    nodes = [
        N("ceo", 10, 42, 130, 68, ["Giám đốc /", "Sự kiện Drive", "(Yêu cầu mới)"]),
        N("ai", 178, 42, 142, 68, ["AI Model", "Hiểu yêu cầu &", "chọn công cụ"], "brand"),
        N("conn", 358, 42, 138, 68, ["Cổng API / MCP", "Kiểm quyền", "(Least Privilege)"], "acc"),
        N("tools", 534, 12, 146, 54, ["Google Sheets", "Bảng HĐ & Công nợ"]),
        N("drive", 534, 82, 146, 54, ["Google Drive", "PDF Báo giá T5"]),
    ]
    edges = [
        E("e1", "ceo", "ai"),
        E("e2", "ai", "conn", lb="gọi hàm JSON"),
        E("e3", "conn", "tools"),
        E("e4", "conn", "drive"),
    ]
    c1 = C(
        "Kết nối qua API (Automation bóc tách)",
        "Hệ thống tự gửi file báo giá PDF tới OpenAI/Claude API để nhận JSON chuẩn rồi đẩy thẳng vào Google Sheets.",
        [
            S("Nhận sự kiện", "Nhà thầu tải báo giá Minh Quân vào thư mục Drive", "Workflow (n8n/Make/Apps Script) đọc nội dung file và đóng gói thành Request API.", on=["ceo"]),
            S("Gọi AI API", "Gửi System Prompt + nội dung báo giá kèm API Key", "API yêu cầu mô hình trả đúng JSON 8 trường (không viết văn dài dòng).",
              on=["ai"], go=["e1"], msg="Request JSON", code='{"model":"gpt-4.1","temperature":0.1,\n "response_format":"json_schema"}'),
            S("Kiểm soát cổng", "Hệ thống nhận JSON 8 dòng & kiểm tra hợp lệ", "API Key cấp quyền gọi mô hình; Google Sheets chỉ cấp quyền ghi vào đúng 1 sheet BaoGia.",
              on=["conn"], go=["e2"], msg="8 dòng JSON", tone={"conn": "ok"}),
            S("Ghi vào Sheets", "Tự động điền 8 dòng vào Google Sheets & chạy công thức", "Công thức Sheets lập tức bắt lỗi dòng #4 lệch +10 triệu mà không cần AI cộng nhẩm.",
              on=["tools"], go=["e3"], msg="Phát hiện +10 tr!", tone={"tools": "ok"}),
        ],
    )
    c2 = C(
        "Kết nối qua MCP (AI chủ động dùng nhiều công cụ)",
        "Giám đốc hỏi: 'Tòa C đang có mấy hợp đồng sắp hết hạn và báo giá cải tạo T5 hiện bao nhiêu?'",
        [
            S("Câu hỏi điều hành", "Giám đốc gõ 1 câu hỏi bằng tiếng Việt tự nhiên", "Câu hỏi cần dữ liệu nằm ở 2 nơi khác nhau: Sheets hợp đồng và Drive báo giá.", on=["ceo"]),
            S("Function Calling", "AI tự nhận ra cần gọi 2 công cụ qua giao thức MCP", "AI không đoán mò; nó phát ra 2 lời gọi hàm đọc dữ liệu có cấu trúc.",
              on=["ai"], go=["e1"], msg="Chọn 2 tool MCP", code="1. sheets.query(toa='C', trangThai='Sắp hết hạn')\n2. drive.read('bao_gia_nha_thau_A_minh_quan.txt')"),
            S("Phân quyền MCP", "Cổng MCP kiểm tra: AI chỉ có quyền CHỈ ĐỌC (Read-only)", "AI được phép đọc Sheets và Drive, nhưng BỊ CHẶN nếu cố sửa hợp đồng hay gửi email tự động.",
              on=["conn"], go=["e2"], msg="Read-only OK", tone={"conn": "ok"}),
            S("Tổng hợp đa nguồn", "Đọc song song cả Sheets & Drive rồi trả lời trong 15 giây",
              "Kết quả: Tòa C có 5 HĐ sắp hết hạn (HD004 chưa có phương án); báo giá Minh Quân 545,8 tr trước VAT (sau sửa lỗi 10 tr). Mọi con số đều có nguồn thật!",
              on=["tools", "drive"], go=["e3", "e4"], msg="Khớp 2 nguồn thật", tone={"tools": "ok", "drive": "ok"}),
        ],
    )
    return spec("Cách kết nối AI với công cụ doanh nghiệp: API Automation và giao thức MCP", 694, 152, nodes, edges, [c1, c2])

