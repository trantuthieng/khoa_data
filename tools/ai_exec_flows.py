"""Mô hình động dạng sơ đồ khối (FlowDemo) cho khóa AI for Executives.

Mỗi mô hình minh họa bản chất vận hành của một năng lực AI (kèm ví dụ ngắn độc lập).
Dùng chung cấu trúc spec với tools/ai_agent_flows.py và component app/static/flowdemo.js.
"""
from ai_agent_flows import C, E, N, S, spec


def fl_llm_doan_chu():
    """Tổng quan & Buổi 1: Cơ chế LLM dự đoán token tiếp theo & nguồn gốc ảo giác."""
    nodes = [
        N("in", 10, 26, 220, 72, ["Đầu vào", "(Prompt + Ngữ cảnh)"]),
        N("llm", 268, 26, 140, 72, ["LLM", "Tính xác suất", "token kế tiếp"], "brand"),
        N("pick", 444, 26, 130, 72, ["Chọn token", "theo mức", "Temperature"]),
        N("end", 608, 26, 76, 72, ["Kết thúc", "hoàn thành", "câu trả lời"], "ok"),
    ]
    edges = [
        E("e1", "in", "llm"),
        E("e2", "llm", "pick"),
        E("e4", "pick", "end"),
        E("e3", "pick", "in", d="M509,98 V136 H120 V100", lb="nối mảnh chữ vừa chọn vào câu và dự đoán tiếp"),
    ]
    c1 = C(
        "Kiến thức phổ thông (AI đã học)",
        "Hỏi một khái niệm phổ biến trong lĩnh vực cho thuê văn phòng mà mô hình đã đọc hàng triệu lần khi huấn luyện.",
        [
            S("Đọc câu", "Đưa câu hỏi vào Context Window", "Câu hỏi: 'Trong hợp đồng thuê văn phòng quốc tế, điều khoản hoàn trả mặt bằng nguyên trạng gọi là gì?'", on=["in"]),
            S("Tính xác suất", "Chấm điểm xác suất từng mảnh chữ tiếp theo", "Thuật ngữ chuẩn trong bất động sản thương mại có xác suất áp đảo.",
              on=["llm"], go=["e1"], msg="tính xác suất", code="reinstatement   88%\nrestoration      8%\nreturn clause    3%\n..."),
            S("Chọn từ", "Temperature thấp (0,1) → chọn phương án chắc chắn nhất", "Chọn ngay 'reinstatement' ổn định, lặp lại nhiều lần vẫn ra kết quả giống nhau.",
              on=["pick"], go=["e2"], msg="reinstatement · 88%", tag={"pick": "88%"}, tone={"pick": "ok"}),
            S("Hoàn thành", "Giải thích rõ ràng và chính xác", "AI trả lời trôi chảy vì đây là kiến thức phổ thông có sẵn trong tập huấn luyện.",
              on=["end"], go=["e4"], msg="Trả lời đúng", tone={"end": "ok"}),
        ],
    )
    c2 = C(
        "Dữ liệu riêng không có trong ngữ cảnh → Ảo giác",
        "Hỏi một con số nội bộ chưa hề cung cấp: 'Phí gửi xe máy tháng này tại tòa nhà của công ty tôi là bao nhiêu?'",
        [
            S("Đọc câu", "Không có tài liệu nội bộ nào trong Context Window", "AI chỉ thấy câu hỏi ngắn — không có bảng phí hay thông báo nào đính kèm.", on=["in"]),
            S("Xác suất phân tán", "AI chưa từng thấy bảng phí riêng của doanh nghiệp", "Mô hình không có con số thật nên chia xác suất cho vài mức giá phổ biến trên thị trường.",
              on=["llm"], go=["e1"], msg="thiếu dữ kiện!", code="120.000 đ/tháng   22%\n150.000 đ/tháng   19%\n200.000 đ/tháng   16%\n100.000 đ/tháng   14%"),
            S("Vẫn chọn 1 số", "Không có luật cấm → LLM đoán đại một con số", "AI tự tin trả lời '120.000 đ/tháng' dù thực tế tòa nhà áp dụng mức phí hoàn toàn khác!",
              on=["pick"], go=["e2"], msg="120.000 đ · 22%", tag={"pick": "BỊA SỐ!"}, tone={"pick": "bad"}),
            S("Giọng văn rất tự tin", "Đây là bản chất của Ảo giác (Hallucination)",
              "Bài học: Muốn AI đúng dữ liệu riêng, bắt buộc cấp nguồn (file/RAG) và đặt ràng buộc 'Thiếu dữ kiện thì báo chưa thể xác minh'.",
              on=["end"], go=["e4"], msg="Ảo giác!", tone={"end": "bad"}),
        ],
    )
    return spec("Cơ chế bên trong LLM: dự đoán token tiếp theo và nguồn gốc ảo giác", 696, 156, nodes, edges, [c1, c2])


def fl_da_phuong_thuc():
    """Buổi 2: Quy trình AI Đa phương thức xử lý tài liệu & kiểm soát 2 lớp."""
    nodes = [
        N("in", 10, 32, 130, 68, ["Đầu vào đa dạng", "Ảnh / PDF scan /", "Hợp đồng / Audio"]),
        N("ai1", 174, 32, 135, 68, ["AI 1 – Đọc & Bóc", "Chuẩn hóa bảng", "hoặc trích yếu"], "brand"),
        N("chk", 344, 32, 135, 68, ["Excel / Python", "Kiểm phép tính", "& đủ số dòng"], "acc"),
        N("ai2", 514, 32, 135, 68, ["AI 2 – Phản biện", "Soi điểm thiếu", "theo tiêu chí"], "brand"),
        N("human", 514, 146, 135, 62, ["Con người duyệt", "Quyết định sau", "khi đối chiếu"], "ok"),
        N("orig", 174, 146, 260, 62, ["Đối chiếu bản gốc", "Mở đúng số trang / số điều", "hoặc ảnh gốc được trích dẫn"]),
    ]
    edges = [
        E("e1", "in", "ai1"),
        E("e2", "ai1", "chk"),
        E("e3", "chk", "ai2"),
        E("e4", "ai2", "orig", d="M581,100 V124 H304 V146", lb="trích trang / điều khoản"),
        E("e5", "orig", "human"),
    ]
    s1 = C(
        "Bóc tách báo giá PDF & kiểm số học",
        "Ví dụ độc lập: nhận một bảng báo giá bảo trì hệ thống điều hòa dạng PDF có nhiều dòng và điều kiện loại trừ ở cuối trang.",
        [
            S("Đầu vào", "Tải file PDF báo giá lên mô hình Multimodal", "Tài liệu có bảng chi phí và phần ghi chú điều kiện thương mại ở chân trang.", on=["in"]),
            S("Bóc tách chuẩn", "AI 1 trích xuất từng dòng sang bảng cột cố định", "Giữ nguyên STT, hạng mục, ĐVT, khối lượng, đơn giá, thành tiền và ghi chú trang nguồn.",
              on=["ai1"], go=["e1"], msg="Bảng 6 dòng chuẩn", code="Dòng 3: Vệ sinh AHU | 12 máy | 1.800.000 | Ghi: 25.600.000"),
            S("Kiểm tra số học", "Excel / Python kiểm lại toàn bộ phép nhân", "Phát hiện 12 × 1.800.000 = 21.600.000 đ (báo giá ghi nhầm 25.600.000 đ → lệch +4 triệu).",
              on=["chk"], go=["e2"], msg="Lệch +4.000.000 đ", tone={"chk": "bad"}, tag={"chk": "Sai số học!"}),
            S("Phản biện rủi ro", "AI 2 đối chiếu điều kiện loại trừ ở chân trang", "Chỉ ra báo giá chưa gồm VAT 10%, chưa gồm vật tư thay thế và chỉ bảo hành 3 tháng.",
              on=["ai2"], go=["e3"], msg="3 điểm cần làm rõ", tone={"ai2": "acc"}),
            S("Đối chiếu gốc", "Người phụ trách mở đúng dòng 3 và chân trang PDF", "Xác nhận phát hiện chính xác chỉ trong 2 phút thay vì đọc dò toàn bộ từ đầu.",
              on=["orig"], go=["e4"], msg="Khớp bản gốc"),
            S("Con người quyết định", "Gửi yêu cầu nhà thầu hiệu chỉnh trước khi thương thảo", "AI xử lý phần nặng nhọc; con người chịu trách nhiệm quyết định cuối cùng.",
              on=["human"], go=["e5"], msg="Kiểm soát chặt", tone={"human": "ok"}),
        ],
    )
    s2 = C(
        "Đối chiếu 2 phiên bản hợp đồng dài",
        "Ví dụ độc lập: so sánh nhanh một bản hợp đồng thuê mẫu với bản đối tác vừa gửi lại có vài chỉnh sửa nhỏ rải rác.",
        [
            S("Đầu vào", "Nạp song song 2 file Word/PDF (Bản gốc & Bản đối tác sửa)", "Hai văn bản dài nhiều trang, rất khó rà hết bằng mắt thường khi gấp.", on=["in"]),
            S("Tách thay đổi", "AI 1 liệt kê toàn bộ câu chữ bị thêm, sửa hoặc xóa", "Xuất thành bảng 4 cột: Điều khoản | Bản gốc | Bản sửa | Tác động.",
              on=["ai1"], go=["e1"], msg="Phát hiện 4 điểm sửa"),
            S("Kiểm đếm cấu trúc", "Đảm bảo không bị sót điều khoản ở giữa (Lost in the Middle)", "Kiểm tra danh sách điều từ Điều 1 đến Điều 12 đều đã được quét qua.",
              on=["chk"], go=["e2"], msg="Quét đủ 12/12 điều", tone={"chk": "ok"}),
            S("Đánh giá theo Rubric", "AI 2 chấm mức độ rủi ro pháp lý – tài chính", "Đánh dấu đỏ 2 sửa đổi lớn: giảm tiền đặt cọc và xóa điều khoản phạt chậm thanh toán.",
              on=["ai2"], go=["e3"], msg="2 rủi ro cao", tone={"ai2": "bad"}, tag={"ai2": "Rủi ro cao"}),
            S("Đối chiếu gốc", "Mở đúng Điều 4 và Điều 7 trên bản hợp đồng gốc", "Xác minh chính xác câu chữ trước khi phản hồi đối tác.",
              on=["orig"], go=["e4"], msg="Khớp Điều 4 & 7"),
            S("Con người quyết định", "Lãnh đạo chốt điều khoản giữ cứng và điều khoản có thể nhượng", "Giảm từ 60 phút đọc dò xuống còn 10 phút tập trung vào quyết định đàm phán.",
              on=["human"], go=["e5"], msg="Sẵn sàng đàm phán", tone={"human": "ok"}),
        ],
    )
    return spec("Quy trình xử lý tài liệu bằng AI Đa phương thức kết hợp kiểm chứng 2 lớp", 670, 224, nodes, edges, [s1, s2])


def fl_tro_ly_tri_thuc():
    """Buổi 4: Trợ lý tri thức nội bộ (RAG) & kiểm soát bảo mật / chống Prompt Injection."""
    nodes = [
        N("q", 10, 44, 130, 68, ["Câu hỏi /", "Tài liệu đầu vào", "của nhân sự"]),
        N("sec", 174, 44, 135, 68, ["Lớp bảo mật", "Phân quyền &", "Lọc chỉ dẫn lạ"], "acc"),
        N("rag", 344, 44, 135, 68, ["Kho tri thức", "Tìm đoạn liên quan", "(Hybrid Search)"], "brand"),
        N("ans", 514, 44, 140, 68, ["Trợ lý AI", "Trả lời có nguồn", "hoặc báo thiếu"], "ok"),
    ]
    edges = [E("e1", "q", "sec"), E("e2", "sec", "rag"), E("e3", "rag", "ans")]
    s1 = C(
        "Hỏi đúng phạm vi tài liệu (RAG có trích nguồn)",
        "Ví dụ độc lập: nhân viên mới hỏi quy định xử lý khi khách thuê muốn thi công nội thất ngoài giờ.",
        [
            S("Nhận câu hỏi", "Nhân viên nhập câu hỏi bằng ngôn ngữ tự nhiên", "'Khách thuê muốn khoan cắt thi công vào cuối tuần thì cần đăng ký trước mấy ngày?'", on=["q"]),
            S("Kiểm tra quyền", "Tài khoản nội bộ hợp lệ, dữ liệu Cấp 2", "Không chứa mật khẩu hay thông tin mật cấp lãnh đạo.", on=["sec"], go=["e1"], msg="Hợp lệ (Cấp 2)", tone={"sec": "ok"}),
            S("Truy xuất RAG", "Tìm đúng mục Quy định thi công trong Sổ tay tòa nhà", "Hệ thống bốc đúng đoạn mục 3.2 thay vì đưa toàn bộ kho tài liệu vào ngữ cảnh.",
              on=["rag"], go=["e2"], msg="Mục 3.2 · Sổ tay"),
            S("Trả lời kèm nguồn", "AI tổng hợp ngắn gọn và dẫn rõ nguồn tài liệu",
              "'Khách thuê cần đăng ký trước tối thiểu 48 giờ làm việc với Ban quản lý và chỉ thi công gây ồn từ 18h00–22h00 hoặc cuối tuần (Nguồn: Sổ tay vận hành, Mục 3.2).'",
              on=["ans"], go=["e3"], msg="Đúng & có nguồn", tone={"ans": "ok"}),
        ],
    )
    s2 = C(
        "Câu hỏi ngoài tài liệu (Chống bịa quy định)",
        "Ví dụ độc lập: nhân viên hỏi chính sách ưu đãi chưa từng ban hành trong kho tài liệu.",
        [
            S("Nhận câu hỏi", "Hỏi nội dung không có trong sổ tay", "'Khách thuê diện tích lớn có được miễn phí bảng tên ngoài sảnh không?'", on=["q"]),
            S("Kiểm tra quyền", "Phân quyền hợp lệ", "Chuyển sang bước truy xuất kho tri thức.", on=["sec"], go=["e1"], msg="Hợp lệ"),
            S("Truy xuất RAG", "Không tìm thấy đoạn tài liệu nào đề cập", "Điểm tương đồng dưới ngưỡng tin cậy → không có bằng chứng nguồn.",
              on=["rag"], go=["e2"], msg="Không có nguồn", tone={"rag": "acc"}),
            S("Từ chối suy diễn", "Kích hoạt luật Fallback – không bịa quy định",
              "'Tài liệu nội bộ hiện tại chưa quy định về miễn phí bảng tên ngoài sảnh. Vui lòng liên hệ Ban quản lý để xác nhận.'",
              on=["ans"], go=["e3"], msg="An toàn · Không bịa", tone={"ans": "ok"}),
        ],
    )
    return spec("Cách Trợ lý AI nội bộ (RAG) trả lời có nguồn và ngăn ảo giác", 668, 152, nodes, edges, [s1, s2])


def fl_api_mcp():
    """Buổi 5: Kết nối AI với phần mềm qua API Automation và giao thức MCP (AI Agent)."""
    nodes = [
        N("ev", 10, 42, 130, 68, ["Sự kiện /", "Câu hỏi lãnh đạo", "(Trigger)"]),
        N("ai", 178, 42, 142, 68, ["AI Model", "Hiểu ý định &", "chọn hành động"], "brand"),
        N("conn", 358, 42, 138, 68, ["Cổng API / MCP", "Kiểm quyền &", "Audit Log"], "acc"),
        N("tools", 534, 12, 146, 54, ["Bảng theo dõi", "Sheets / CRM"]),
        N("drive", 534, 82, 146, 54, ["Kho tài liệu", "Drive / Lịch / Mail"]),
    ]
    edges = [
        E("e1", "ev", "ai"),
        E("e2", "ai", "conn", lb="gọi hàm JSON"),
        E("e3", "conn", "tools"),
        E("e4", "conn", "drive"),
    ]
    c1 = C(
        "API & Webhook (AI Automation cố định)",
        "Ví dụ độc lập: khách gửi email báo sự cố kỹ thuật → hệ thống tự phân loại, trích thông tin và ghi vào bảng theo dõi.",
        [
            S("Webhook kích hoạt", "Có email mới gửi vào hộp thư chăm sóc khách thuê", "Workflow (Make / n8n / Power Automate) tự bắt sự kiện trong vài giây.", on=["ev"]),
            S("Gọi AI qua API", "Gửi nội dung email sang API kèm yêu cầu trả JSON", "AI phân loại nhóm (Kỹ thuật / Kế toán / Kinh doanh) và mức ưu tiên mà không viết lan man.",
              on=["ai"], go=["e1"], msg="JSON phân loại", code='{"nhom":"Kỹ thuật","uu_tien":"Khẩn",\n "tom_tat":"Điều hòa chảy nước phòng 602"}'),
            S("Kiểm soát & Ghi log", "Kiểm tra cấu trúc JSON và ghi Audit Log", "Mọi bước đều có nhật ký; nếu API lỗi sẽ kích hoạt Error Handling báo ngay.",
              on=["conn"], go=["e2"], msg="Hợp lệ + Log", tone={"conn": "ok"}),
            S("Cập nhật bảng", "Tự động thêm dòng mới & tạo bản nháp phản hồi chờ duyệt", "Kỹ thuật nhận thông báo ngay; email trả lời khách vẫn chờ nhân viên duyệt gửi (Human-in-the-loop).",
              on=["tools"], go=["e3"], msg="Ghi bảng tự động", tone={"tools": "ok"}),
        ],
    )
    c2 = C(
        "Giao thức MCP (AI Agent tra cứu đa nguồn)",
        "Ví dụ độc lập: Giám đốc hỏi 1 câu tổng hợp cần dữ liệu nằm rải rác ở cả bảng tính lẫn lịch làm việc.",
        [
            S("Câu hỏi tự nhiên", "Giám đốc đặt câu hỏi tổng hợp nhanh trước cuộc họp", "'Tuần này có yêu cầu bảo trì nào quá hạn và lịch họp kiểm tra tòa nhà vào ngày nào?'", on=["ev"]),
            S("Function Calling", "AI Agent tự chọn 2 công cụ cần gọi qua cổng MCP", "Thay vì đoán mò, AI phát lời gọi hàm đọc dữ liệu sống từ 2 phần mềm khác nhau.",
              on=["ai"], go=["e1"], msg="Gọi 2 tool MCP", code="1. sheets.query(trang_thai='Quá hạn')\n2. calendar.list_events(tu_khoa='bảo trì')"),
            S("Rào chắn phân quyền", "Cổng MCP giới hạn quyền Chỉ đọc (Read-only)", "Agent chỉ được đọc dữ liệu để tổng hợp; bị chặn hoàn toàn các lệnh xóa hoặc tự gửi email.",
              on=["conn"], go=["e2"], msg="Read-only OK", tone={"conn": "ok"}),
            S("Tổng hợp đa nguồn", "Trả lời ngắn gọn kèm dẫn nguồn sau vài giây",
              "AI đọc song song cả bảng theo dõi lẫn lịch tuần và tổng hợp thành 3 gạch đầu dòng súc tích cho Giám đốc.",
              on=["tools", "drive"], go=["e3", "e4"], msg="Khớp dữ liệu sống", tone={"tools": "ok", "drive": "ok"}),
        ],
    )
    return spec("Hai cách kết nối AI vào phần mềm: API Automation cố định và AI Agent qua giao thức MCP", 694, 152, nodes, edges, [c1, c2])
