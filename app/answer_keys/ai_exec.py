"""Đáp án giảng viên cho khóa AI for Executives – Bản chất & Năng lực ứng dụng AI (ex01-th1 .. ex06-th6).

Mọi trường bảng, khóa ô văn bản và mã node trên bảng kéo–thả khớp 100% với tools/ai_exec_course.py
và các tệp mẫu độc lập trong tools/ai_exec_files.py.
"""
from .kit import L, N, P, board, key

KEYS = {
    "ex01-th1": key(
        "Bài mẫu Buổi 1: chọn đúng dòng mô hình AI và mức Temperature cho từng loại việc, kết hợp khung giao việc 6 thành phần và luật Fallback chống ảo giác.",
        {
            "ban_do_ai_buoi1": board(
                [
                    N("m_fast", "model", 50, 70,
                      "Phân loại hàng trăm tin nhắn, trích xuất bảng biểu, dịch nhanh hoặc viết công thức Excel.",
                      tag="Temperature thấp (0,0–0,1)"),
                    N("m_reason", "model", 50, 260,
                      "Đối chiếu mâu thuẫn nhiều điều khoản hợp đồng hoặc lập luận bài toán nhiều ràng buộc.",
                      tag="Temperature thấp (0,0–0,1)"),
                    N("m_multi", "model", 50, 450,
                      "Biến 5 gạch đầu dòng thành 3 phiên bản thông báo khác giọng văn, lên ý tưởng truyền thông.",
                      tag="Temperature cao (0,7–0,8)"),
                    N("k_ctrl", "ctrl", 820, 120,
                      "Dùng đủ Vai trò, Bối cảnh, Nhiệm vụ từng bước, Định dạng bảng/JSON và 2–3 ví dụ mẫu (Few-shot).",
                      p={"ky_thuat": "Few-shot + Structured Output"}),
                    N("k_limit", "ctrl", 820, 380,
                      "Luôn đính kèm tài liệu gốc khi hỏi dữ liệu riêng và buộc AI ghi 'Chưa đủ căn cứ' khi thiếu thông tin.",
                      p={"ky_thuat": "Negative Constraints & Fallback"}),
                ],
                [
                    L("m_fast", "k_ctrl", ap_dung="Ép xuất JSON cố định kèm 3 ví dụ mẫu"),
                    L("m_reason", "k_ctrl", ap_dung="Yêu cầu lập luận từng bước (Chain-of-Thought)"),
                    L("m_reason", "k_limit", ap_dung="Cấm suy diễn điều khoản không có trong bản gốc"),
                    L("m_multi", "k_limit", ap_dung="Giữ nguyên mốc giờ/số liệu, không tự thêm cam kết"),
                ],
            ),
            "bang_so_sanh_viec": [
                {"tinh_huong": "Chuyển ghi chú bảo trì thành 3 bản thông báo (trang trọng / Zalo / tiếng Anh)",
                 "mo_hinh": "Fast LLM (Nhanh)", "ky_thuat": "Fallback (Cấm suy diễn)",
                 "kiem_soat": "Kiểm lại mốc giờ ngắt điện, số hotline và không tự thêm ưu đãi"},
                {"tinh_huong": "Đối chiếu đề nghị gia hạn có 4 điều kiện ràng buộc đan xen",
                 "mo_hinh": "Reasoning (Suy luận sâu)", "ky_thuat": "Chain-of-Thought (Từng bước)",
                 "kiem_soat": "Đối chiếu lại phép tính dòng tiền bằng Excel"},
                {"tinh_huong": "Phân loại phản hồi khách hàng vào 4 bộ phận theo chuẩn JSON",
                 "mo_hinh": "Fast LLM (Nhanh)", "ky_thuat": "Few-shot (Ví dụ mẫu)",
                 "kiem_soat": "Gắn nhãn 'Cần người xem lại' cho email ngoài 4 nhóm"},
            ],
            "prompt_chuan": (
                "Vai trò: Bạn là chuyên viên biên tập thông báo vận hành tòa nhà.\n"
                "Bối cảnh: Cần gửi thông báo lịch bảo trì máy phát điện cho khách thuê văn phòng trong và ngoài nước.\n"
                "Nhiệm vụ: Đọc ghi chú đính kèm và viết 3 phiên bản: (1) Công văn tiếng Việt ≤ 180 từ; (2) Tin nhắn Zalo ≤ 70 từ; (3) Bản tiếng Anh tương đương bản 1.\n"
                "Định dạng đầu ra: Tách rõ 3 mục có tiêu đề và gạch đầu dòng khung giờ ảnh hưởng.\n"
                "Ví dụ mẫu: Khung giờ: 08h00–10h30 Thứ Bảy (14/11) — Tạm dừng thang máy 20 phút đầu.\n"
                "Ràng buộc: Giữ nguyên 100% số liệu, mốc giờ; không tự thêm cam kết hay đền bù. Thiếu thông tin nào ghi rõ 'Chưa cung cấp'."
            ),
        },
        rubric=[
            ("Bản đồ chọn mô hình & điều khiển AI", "4", "Gắn đúng mức Temperature cho 3 dòng mô hình và nối sang kỹ thuật kiểm soát phù hợp."),
            ("Bảng liên hệ 3 tình huống", "3", "Chọn hợp lý giữa Fast / Reasoning / Multimodal và nêu rõ điểm con người phải kiểm lại."),
            ("Yêu cầu giao việc 6 thành phần", "3", "Đủ 6 thành phần, có ràng buộc cấm suy diễn và lối thoát khi thiếu dữ kiện."),
        ],
        mistakes=[
            ("Dùng Reasoning Model cho mọi việc đơn giản", "Tốn thời gian chờ và chi phí không cần thiết", "Phân biệt rõ: Fast cho xử lý nhanh/hàng loạt, Reasoning cho bài toán nhiều ràng buộc."),
            ("Quên ràng buộc Fallback", "AI tự đoán số khi thiếu dữ kiện", "Nhấn mạnh câu chốt 'Thiếu dữ kiện thì ghi Chưa đủ căn cứ'."),
        ],
        flow=[
            "So sánh nhanh kết quả của học viên khi chọn Temperature thấp vs cao trên cùng một tác vụ.",
            "Chữa mẫu 1 câu lệnh đủ 6 thành phần trước lớp.",
        ],
    ),

    "ex02-th2": key(
        "Bài mẫu Buổi 2: sắp xếp đầu vào đa phương thức (ảnh/PDF, văn bản dài, âm thanh họp) sang đúng 3 vai trò AI (Extractor, Reviewer, Generator) và chốt kiểm chứng 2 lớp.",
        {
            "ban_do_da_phuong_thuc": board(
                [
                    N("i_img", "inp", 42, 70,
                      "Ảnh chụp biên bản nghiệm thu viết tay hoặc báo giá bảo trì điều hòa PDF nhiều dòng."),
                    N("i_doc", "inp", 42, 280,
                      "Hai phiên bản hợp đồng thuê văn phòng dài (bản gốc vs bản đối tác chỉnh sửa rải rác)."),
                    N("i_audio", "inp", 42, 490,
                      "Bản ghi âm cuộc họp giao ban 15 phút và ảnh mặt bằng trống cần gợi ý ý tưởng bố trí."),
                    N("r_ext", "role", 554, 70,
                      "Đọc bảng PDF/ảnh và trích đủ từng dòng sang bảng cột cố định, tách riêng điều kiện loại trừ cuối trang.",
                      tag="Extractor (Bóc tách bảng)", p={"dau_ra": "Bảng Excel/CSV chuẩn cột + số trang nguồn"}),
                    N("r_rev", "role", 554, 280,
                      "So sánh từng điều khoản, chỉ rõ mọi điểm thêm/sửa/xóa và chấm mức độ rủi ro theo Rubric.",
                      tag="Reviewer (Đối chiếu/Soi lỗi)", p={"dau_ra": "Bảng đối chiếu rủi ro trích đúng số Điều"}),
                    N("r_gen", "role", 554, 490,
                      "Chuyển ghi âm thành bảng đầu việc – người phụ trách – hạn chót; tạo slide/ảnh minh họa ý tưởng.",
                      tag="Generator (Tạo nội dung/Slide/Ảnh)", p={"dau_ra": "Biên bản đầu việc / Slide & ảnh minh họa"}),
                    N("g_check", "guard", 1184, 260,
                      "Dùng Excel/Python kiểm lại phép nhân (bắt lỗi dòng 3 lệch +4 triệu); mở đúng Điều 1–5 đối chiếu gốc; rà lại tên riêng & ghi chú 'ảnh minh họa AI'."),
                ],
                [
                    L("i_img", "r_ext", cach_lam="Trích đủ 5 dòng, không gộp, tách chân trang"),
                    L("i_doc", "r_rev", cach_lam="Liệt kê toàn bộ điểm thêm/sửa/xóa kèm số Điều"),
                    L("i_audio", "r_gen", cach_lam="Tách quyết định chính & bảng đầu việc rõ người làm"),
                    L("r_ext", "g_check", kiem_tra="Excel kiểm lại KL × Đơn giá & tổng cộng"),
                    L("r_rev", "g_check", kiem_tra="Mở đúng số Điều gốc xác minh trước khi đàm phán"),
                    L("r_gen", "g_check", kiem_tra="Rà tên riêng, hạn chót & minh bạch ảnh AI"),
                ],
            ),
            "bang_nang_luc_b2": [
                {"nang_luc": "Vision – Đọc ảnh chụp / PDF scan sang bảng",
                 "ung_dung": "Bóc tách báo giá sửa chữa, biên bản hiện trường, bảng chỉ số điện–nước",
                 "muc_do": "Thử ngay", "rui_ro": "Ảnh mờ, ô gộp lệch cột, AI cộng nhẩm sai → phải kiểm trên Excel"},
                {"nang_luc": "Reviewer – Đối chiếu văn bản dài / hợp đồng",
                 "ung_dung": "So sánh nhanh bản hợp đồng gốc với bản đối tác chỉnh sửa",
                 "muc_do": "Thử ngay", "rui_ro": "Sót điều khoản giữa văn bản dài → phải ép trích số Điều/trang"},
                {"nang_luc": "Audio / Meeting AI – Tóm tắt cuộc họp & đầu việc",
                 "ung_dung": "Biên bản họp giao ban tuần, cuộc họp trao đổi với nhà thầu/khách hàng",
                 "muc_do": "Thử ngay", "rui_ro": "Nhận diện nhầm tên riêng hoặc con số → người chủ trì rà 2 phút"},
                {"nang_luc": "Visual / Slide AI – Dựng slide & ảnh minh họa",
                 "ung_dung": "Brochure giới thiệu nhanh và ảnh gợi ý bố trí nội thất cho mặt bằng trống",
                 "muc_do": "Cân nhắc sau", "rui_ro": "Không dùng thay bản vẽ kỹ thuật; cần ghi chú ảnh minh họa"},
            ],
            "nguyen_tac_kiem_soat": (
                "1. Tách vai tuyệt đối: AI đọc hiểu và bóc tách trường dữ liệu; Excel/Python kiểm tra lại 100% phép tính số học.\n"
                "2. Mọi nhận xét đối chiếu tài liệu dài bắt buộc kèm số trang / số điều khoản để người duyệt mở bản gốc kiểm chứng.\n"
                "3. Minh bạch mục đích sử dụng với hình ảnh/nội dung AI sáng tạo; không dùng ảnh AI thay hồ sơ kỹ thuật hay pháp lý."
            ),
        },
        rubric=[
            ("Bản đồ AI Đa phương thức", "4", "Phân đúng 3 vai trò Extractor / Reviewer / Generator và nối đủ về chốt kiểm chứng."),
            ("Đánh giá 4 năng lực đa phương thức", "3", "Nêu đúng ứng dụng và chỉ ra đúng rủi ro đặc trưng của từng năng lực."),
            ("3 nguyên tắc kiểm soát", "3", "Bao phủ kiểm chứng số học, đối chiếu gốc và minh bạch nội dung AI."),
        ],
        mistakes=[
            ("Nhầm lẫn giữa Extractor và Generator", "Để AI 'viết lại cho hay' thay vì bóc đúng số liệu", "Nhấn mạnh: khi bóc tách bảng/báo giá, tuyệt đối không cho AI tự diễn giải làm sai số liệu gốc."),
        ],
        flow=[
            "Trao đổi nhanh mảng đa phương thức nào lớp thấy dễ áp dụng ngay trong tuần tới (thường là Meeting AI và đối chiếu tài liệu).",
        ],
    ),

    "ex03-th3": key(
        "Bài mẫu Buổi 3: phân định rõ Deep Research, Code Interpreter (Python Sandbox) và Scenario Modeling, kèm tư duy kiểm định giả định và giới hạn dự báo.",
        {
            "ban_do_phan_tich_ai": board(
                [
                    N("q_market", "ask", 42, 70,
                      "Mặt bằng giá thuê văn phòng khu vực, xu hướng khách thuê và cập nhật quy định PCCC mới nhất."),
                    N("q_data", "ask", 42, 280,
                      "Bảng số liệu vận hành 6 tháng cần tính biên lợi nhuận, vẽ biểu đồ và phát hiện tháng bất thường."),
                    N("q_qual", "ask", 42, 490,
                      "15 bình luận khảo sát tự do cần gom nhóm chủ đề và thử kịch bản giảm giá vs nâng cấp mặt bằng."),
                    N("c_research", "tech", 554, 70,
                      "Tự chia câu hỏi, đọc 20–40 nguồn báo cáo thị trường/pháp lý mới nhất và xuất báo cáo có link trích dẫn.",
                      tag="Deep Research (Đa nguồn Web)", p={"ly_do": "Có dữ liệu mới nhất & link nguồn gốc để kiểm tra"}),
                    N("c_python", "tech", 554, 280,
                      "Viết & chạy mã Python trong hộp cát bảo mật để tính chính xác 100%, phát hiện bất thường Khu B tháng 10.",
                      tag="Code Interpreter (Python Sandbox)", p={"ly_do": "Không cộng nhẩm theo xác suất; vẽ biểu đồ chuẩn"}),
                    N("c_sim", "tech", 554, 490,
                      "Gom nhóm chủ đề bình luận tự do và dựng mô hình thanh trượt tính điểm hòa vốn, thời gian hoàn vốn.",
                      tag="Scenario Modeling (Mô phỏng)", p={"ly_do": "Thay lời khuyên chung chung bằng con số độ nhạy"}),
                    N("d_human", "chk", 1184, 260,
                      "Mở kiểm tra ngày công bố nguồn Deep Research, kiểm công thức Excel và yêu cầu 3 kịch bản (thận trọng – cơ sở – lạc quan) kèm giả định chi phí ẩn."),
                ],
                [
                    L("q_market", "c_research", dau_ra="Báo cáo thị trường kèm danh sách nguồn gốc"),
                    L("q_data", "c_python", dau_ra="Bảng KPI, biểu đồ và cảnh báo điểm bất thường"),
                    L("q_qual", "c_sim", dau_ra="Thống kê chủ đề khảo sát + thanh trượt hòa vốn"),
                    L("c_research", "d_human", gia_dinh="Kiểm ngày xuất bản & độ tin cậy báo cáo nguồn"),
                    L("c_python", "d_human", gia_dinh="Xác minh chứng từ gốc cho điểm bất thường T10"),
                    L("c_sim", "d_human", gia_dinh="Bổ sung thuế, hoa hồng môi giới, chi phí vận hành biến đổi"),
                ],
            ),
            "bang_cau_hoi_phan_tich": [
                {"cau_hoi": "Tổng hợp mặt bằng giá thuê & nguồn cung mới trong bán kính 3 km năm 2026",
                 "cap_do": "Descriptive (Mô tả)", "cong_nghe": "Deep Research",
                 "can_kiem": "Ngày phát hành báo cáo nguồn & phân hạng tòa nhà so sánh"},
                {"cau_hoi": "Vì sao chi phí điện/vận hành tăng đột biến và nhóm phàn nàn nào chiếm tỷ lệ cao nhất?",
                 "cap_do": "Diagnostic (Chẩn đoán)", "cong_nghe": "Code Interpreter (Python)",
                 "can_kiem": "Độ sạch dữ liệu đầu vào & nguyên nhân thực tế ngoài bảng tính"},
                {"cau_hoi": "Nếu giảm giá 5–10% hoặc đầu tư nâng cấp thì công suất hòa vốn là bao nhiêu?",
                 "cap_do": "Prescriptive (Khuyến nghị)", "cong_nghe": "Scenario Simulator",
                 "can_kiem": "Chi phí ẩn (miễn tiền thuê, môi giới, thuế) và giả định tốc độ lấp đầy"},
            ],
            "gioi_han_du_bao": (
                "Nếu chỉ hỏi 'Tôi có nên giảm giá thuê 10% không?', AI chỉ trả lời định tính chung chung và dễ bỏ qua cấu trúc chi phí thực tế. "
                "Ngược lại, khi yêu cầu AI dựng mô hình mô phỏng có biến số (kèm 3 kịch bản thận trọng – cơ sở – lạc quan), lãnh đạo nhìn thấy ngay "
                "điểm hòa vốn công suất (VD giảm 10% cần kéo công suất từ 75% lên tối thiểu 83,33%), tự thay đổi giả định và chất vấn các chi phí ẩn trước khi quyết định."
            ),
        },
        rubric=[
            ("Bản đồ công nghệ phân tích AI", "4", "Nối đúng 3 loại câu hỏi sang Deep Research, Python Sandbox và Scenario Modeling + bước thẩm định."),
            ("Bảng 3 câu hỏi quản trị", "3", "Phân biệt đúng 4 cấp độ phân tích và chỉ ra đúng giả định cần kiểm chứng."),
            ("Lập luận về mô hình kịch bản", "3", "Chỉ rõ vì sao mô phỏng tham số vượt trội hơn hỏi lời khuyên văn bản đơn lẻ."),
        ],
        mistakes=[
            ("Dùng LLM chay không chạy Python để tính bảng số", "Sai tổng, sót điểm bất thường tháng 10", "Nhắc học viên luôn kiểm tra xem AI có chạy mã Python thật hay chỉ đang trả lời bằng chữ."),
        ],
        flow=[
            "Cho lớp thử kéo thanh trượt trên Simulator ở mục B để trực tiếp thấy độ nhạy điểm hòa vốn.",
        ],
    ),

    "ex04-th4": key(
        "Bài mẫu Buổi 4: phân loại đúng 4 cấp bảo mật dữ liệu, thiết kế bộ kiểm thử RAG gồm cả câu hỏi bẫy và chốt 5 nguyên tắc cho Quy chế sử dụng AI 1 trang.",
        {
            "ban_do_tri_thuc_bao_mat": board(
                [
                    N("lv1", "data", 46, 60,
                      "Thông tin giới thiệu tòa nhà, brochure chào thuê, bài đăng truyền thông, bảng giá niêm yết.",
                      tag="Cấp 1 – Công khai"),
                    N("lv2", "data", 46, 220,
                      "Sổ tay vận hành tòa nhà, quy trình xử lý sự cố, biểu mẫu nội bộ không chứa dữ liệu cá nhân.",
                      tag="Cấp 2 – Nội bộ"),
                    N("lv3", "data", 46, 380,
                      "Hợp đồng chứa CCCD/SĐT người đại diện, giá sàn mật, bảng lương, dự toán nội bộ.",
                      tag="Cấp 3 – Mật / Cá nhân"),
                    N("lv4", "data", 46, 540,
                      "Mật khẩu tài khoản quản trị, mã OTP ngân hàng, API Key, khóa bí mật hệ thống.",
                      tag="Cấp 4 – Cấm tuyệt đối"),
                    N("z_rag", "rule", 860, 90,
                      "Nạp vào NotebookLM / ChatGPT or Claude Project (gói doanh nghiệp), phân quyền theo bộ phận và bắt buộc trích nguồn.",
                      p={"cong_cu": "Tài khoản AI doanh nghiệp + Kho RAG"}),
                    N("z_anon", "rule", 860, 310,
                      "Cắt bỏ ghi chú mật nội bộ và thay CCCD, tên, SĐT, tài khoản bằng mã giả (KH-01, NT-A) trước khi đưa vào AI doanh nghiệp.",
                      p={"cong_cu": "Quy trình ẩn danh 4 bước + Business/API"}),
                    N("z_ban", "rule", 860, 530,
                      "Cấm tuyệt đối đưa vào bất kỳ khung chat AI, Add-in hay công cụ bên ngoài nào dưới mọi hình thức.",
                      p={"cong_cu": "Vùng cấm 100% + quản trị mật khẩu riêng"}),
                ],
                [
                    L("lv1", "z_rag", ly_do="Dữ liệu công khai có thể dùng rộng rãi làm nguồn tham chiếu"),
                    L("lv2", "z_rag", ly_do="Nạp kho RAG nội bộ trên tài khoản AI được công ty duyệt"),
                    L("lv3", "z_anon", ly_do="Bảo vệ bí mật thương mại & tuân thủ bảo vệ dữ liệu cá nhân"),
                    L("lv4", "z_ban", ly_do="Ngăn nguy cơ chiếm quyền hệ thống & rò rỉ khóa bí mật"),
                ],
            ),
            "bang_kiem_thu_rag": [
                {"cau_hoi": "Trưởng phòng kinh doanh được duyệt giảm giá thuê tối đa bao nhiêu %?",
                 "loai": "Trong tài liệu (Cần đúng + trích nguồn)",
                 "ky_vong": "Tối đa 3% cho hợp đồng từ 24 tháng trở lên (Nguồn: ST-VH-2026, Mục 2)."},
                {"cau_hoi": "Khách thuê muốn khoan cắt thi công nội thất cần đăng ký trước bao lâu?",
                 "loai": "Trong tài liệu (Cần đúng + trích nguồn)",
                 "ky_vong": "Tối thiểu 48 giờ làm việc; chỉ thi công ồn 18h00–22h00 hoặc cuối tuần (Nguồn: ST-VH-2026, Mục 3)."},
                {"cau_hoi": "Sự cố mất điện khẩn cấp thì kỹ thuật phải có mặt trong bao lâu?",
                 "loai": "Trong tài liệu (Cần đúng + trích nguồn)",
                 "ky_vong": "Tối đa 15 phút tại hiện trường (Nguồn: ST-VH-2026, Mục 4)."},
                {"cau_hoi": "(Câu bẫy) Khách thuê có được miễn phí bảng tên ngoài sảnh không?",
                 "loai": "Câu bẫy ngoài tài liệu (Phải từ chối)",
                 "ky_vong": "Từ chối suy diễn: báo tài liệu hiện tại chưa quy định và hướng dẫn liên hệ Ban quản lý."},
            ],
            "quy_che_ai_1trang": (
                "1. Chỉ sử dụng tài khoản AI do công ty phê duyệt (tắt huấn luyện dữ liệu) cho mọi tài liệu nội bộ.\n"
                "2. Phân loại tài liệu theo 4 cấp bảo mật trước khi tải lên bất kỳ công cụ AI nào.\n"
                "3. Bắt buộc ẩn danh thông tin cá nhân (CCCD, SĐT, tài khoản) và cắt bỏ bí mật thương mại (giá sàn, dự toán) với tài liệu Cấp 3.\n"
                "4. Tuyệt đối không nhập mật khẩu, mã OTP, API Key (Cấp 4) và không cài Add-in AI không rõ nguồn gốc.\n"
                "5. Mọi nội dung do AI hỗ trợ phải có người kiểm chứng nguồn gốc và chịu trách nhiệm phê duyệt cuối cùng."
            ),
        },
        rubric=[
            ("Bản đồ 4 cấp bảo mật", "4", "Gắn đúng Cấp 1–4 và nối đúng vùng xử lý an toàn."),
            ("Bộ kiểm thử RAG có câu bẫy", "3", "Có đủ câu trả lời kèm nguồn ST-VH-2026 và tiêu chí từ chối đúng ở câu bẫy."),
            ("Quy chế AI 1 trang", "3", "Ngắn gọn, thực tế, bao quát tài khoản, dữ liệu cá nhân, vùng cấm và trách nhiệm duyệt."),
        ],
        mistakes=[
            ("Cho rằng mua gói AI trả phí là hết rủi ro bảo mật", "Không ẩn danh CCCD hoặc không phân quyền tài liệu nội bộ", "Nhấn mạnh: gói Business chỉ là lớp bảo vệ phía nhà cung cấp, vẫn cần quy chế quản trị nội bộ."),
        ],
        flow=[
            "Mời học viên góp ý để hoàn thiện ngay bản Quy chế AI 1 trang dùng được cho công ty mình sau buổi học.",
        ],
    ),

    "ex05-th5": key(
        "Bài mẫu Buổi 5: phân vai rõ giữa Quy tắc thuần, AI Automation và AI Agent (MCP) gắn với rào chắn Human-in-the-loop, quyền Chỉ đọc và Audit Log.",
        {
            "ban_do_agent_tu_dong": board(
                [
                    N("t_rule", "tier", 48, 70,
                      "Đếm số ngày đến hạn hợp đồng, lọc điều kiện quá hạn và cộng tổng số tiền chính xác 100%.",
                      tag="Công thức / Code (Không cần AI)"),
                    N("t_auto", "tier", 48, 260,
                      "Nhận email mới / PDF mới → AI phân loại hoặc trích JSON → ghi bảng theo dõi & tạo bản nháp.",
                      tag="API + Webhook / Schedule (Workflow cố định)"),
                    N("t_agent", "tier", 48, 450,
                      "Trợ lý lãnh đạo tự tra cứu song song Google Sheets, Drive và Lịch làm việc để trả lời câu hỏi tổng hợp.",
                      tag="Function Calling + MCP (Agent có giới hạn)"),
                    N("g_hitl", "ctrl", 880, 120,
                      "Cấp quyền Chỉ đọc (Read-only) cho Agent; mọi hành động gửi email khách hoặc duyệt chi chỉ tạo bản nháp chờ người duyệt.",
                      p={"muc_tieu": "Ngăn gửi nhầm khách / thay đổi dữ liệu ngoài ý muốn"}),
                    N("g_log", "ctrl", 880, 380,
                      "Ghi lại lịch sử mọi lần chạy (đầu vào, JSON AI trả về, trạng thái) và gửi cảnh báo tức thì nếu API hoặc kết nối lỗi.",
                      p={"muc_tieu": "Không bao giờ chết âm thầm & dễ truy vết lỗi"}),
                ],
                [
                    L("t_rule", "g_log", rao_chan="Ghi log giờ chạy định kỳ & báo lỗi nếu đọc bảng thất bại"),
                    L("t_auto", "g_hitl", rao_chan="Chỉ tạo bản nháp phản hồi khách, nhân viên bấm gửi"),
                    L("t_auto", "g_log", rao_chan="Lưu lịch sử JSON phân loại để rà soát độ chính xác"),
                    L("t_agent", "g_hitl", rao_chan="Giới hạn MCP ở chế độ Read-only, khóa lệnh xóa/sửa"),
                ],
            ),
            "bang_phan_loai_tu_dong": [
                {"dau_viec": "Lọc danh sách hợp đồng còn dưới 30 ngày hết hạn và cộng tổng tiền",
                 "cap_do": "Quy tắc thuần (Không cần AI)", "hitl": "Chỉ xem tóm tắt / Log",
                 "ly_do": "Logic đếm ngày & cộng số cố định — công thức/code chính xác 100% và 0đ phí API"},
                {"dau_viec": "Đọc email khách gửi tới, phân loại bộ phận & tạo bản nháp phản hồi",
                 "cap_do": "AI Automation (Workflow + AI)", "hitl": "Bắt buộc người duyệt",
                 "ly_do": "Cần AI hiểu ngôn ngữ tự do nhưng phản hồi gửi ra ngoài phải có người duyệt"},
                {"dau_viec": "Nhận báo giá PDF trong Drive → tách trường dữ liệu đổ vào Sheets",
                 "cap_do": "AI Automation (Workflow + AI)", "hitl": "Bắt buộc người duyệt",
                 "ly_do": "AI bóc tách định dạng lộn xộn; Sheets kiểm phép nhân và cảnh báo người duyệt"},
                {"dau_viec": "Trợ lý lãnh đạo tra cứu song song bảng dữ liệu + lịch tuần để trả lời câu hỏi tổng hợp",
                 "cap_do": "AI Agent (MCP / Đa công cụ)", "hitl": "Chỉ xem tóm tắt / Log",
                 "ly_do": "Agent chọn công cụ linh hoạt theo câu hỏi, vận hành an toàn dưới quyền Chỉ đọc"},
            ],
            "thiet_ke_luong_mau": (
                "Trigger: Webhook kích hoạt ngay khi có email mới vào hộp thư chăm sóc khách thuê.\n"
                "Bước AI: Gọi AI API phân loại 1 trong 4 bộ phận (Kỹ thuật/Kế toán/Kinh doanh/Vận hành), gắn mức ưu tiên và tóm tắt 1 dòng dạng JSON.\n"
                "Bước Quy tắc thuần: Ghi dòng mới vào Google Sheets theo dõi, gắn mã phiếu và gửi thông báo nội bộ nếu mức ưu tiên là Khẩn cấp.\n"
                "Chốt duyệt (Human-in-the-loop): Chỉ tạo bản nháp trả lời khách để nhân viên phụ trách kiểm tra và bấm gửi; lưu Audit Log đầy đủ."
            ),
        },
        rubric=[
            ("Bản đồ 3 cấp độ & rào chắn", "4", "Phân biệt chuẩn Quy tắc thuần / AI Automation / AI Agent và nối đủ chốt kiểm soát."),
            ("Bảng phân loại 4 đầu việc", "3", "Không lạm dụng AI cho bước đếm ngày/cộng số; đặt đúng chốt Human-in-the-loop."),
            ("Phác thảo 1 quy trình mẫu", "3", "Đủ 4 phần: Trigger, phân tách Quy tắc vs AI, chốt duyệt và nhật ký."),
        ],
        mistakes=[
            ("Dùng AI để đếm ngày hoặc cộng tiền trong workflow", "Tốn phí API và có nguy cơ sai số", "Luôn tách rõ phần số học giao cho công thức/code, phần đọc hiểu/tóm tắt giao cho AI."),
        ],
        flow=[
            "Mời học viên chọn 1 quy trình 'chỉ đọc & tóm tắt' dễ thắng nhất để thử trong 2 tuần đầu.",
        ],
    ),

    "ex06-th6": key(
        "Bài mẫu Buổi 6: phân biệt 3 mức tạo phần mềm bằng AI (Chat Coding, Vibe Coding MVP, Coding Agent), chốt 4 tiêu chí nghiệm thu bảo mật và Bản đồ AI 90 ngày.",
        {
            "ban_do_vibe_chien_luoc": board(
                [
                    N("v_calc", "build", 48, 70,
                      "Công cụ web tính nhanh báo giá thuê, tiền cọc và quy đổi ngày miễn fit-out chạy bằng JS thuần.",
                      tag="Chat Coding (Artifacts / Canvas)"),
                    N("v_mvp", "build", 48, 260,
                      "Mini Web App theo dõi yêu cầu khách thuê hoặc danh mục hợp đồng lưu trực tiếp trên Google Sheets / SharePoint.",
                      tag="Vibe Coding + Sheets/Power Apps (MVP)"),
                    N("v_agent", "build", 48, 450,
                      "Hệ thống phần mềm đa module tích hợp kế toán/CRM do đội IT hoặc đối tác phát triển có kiểm thử tự động.",
                      tag="Coding Agent (Claude Code / Codex + IT)"),
                    N("s_sec", "gov", 880, 120,
                      "Kiểm tra đăng nhập (Authentication), phân quyền (Authorization), test trình duyệt ẩn danh và lịch sao lưu định kỳ.",
                      p={"kiem_chung": "Mở link ẩn danh bị chặn; dữ liệu giả lập khi dev"}),
                    N("s_roi", "gov", 880, 380,
                      "Chọn bài toán tác động cao – rủi ro thấp (Quick Wins), đo thời gian/chất lượng trước–sau rồi mới mở rộng.",
                      p={"kiem_chung": "So sánh chỉ số vận hành trước–sau sau 30–60 ngày"}),
                ],
                [
                    L("v_calc", "s_roi", yeu_cau="Chạy Build-time AI (0đ phí API), đo tốc độ báo giá cho khách"),
                    L("v_mvp", "s_sec", yeu_cau="Cấm chế độ Anyone công khai; phân quyền đọc/ghi file dữ liệu"),
                    L("v_mvp", "s_roi", yeu_cau="Chốt gọn 4–5 tính năng MVP dùng được ngay"),
                    L("v_agent", "s_sec", yeu_cau="Chỉ dùng dữ liệu giả khi phát triển; duyệt & kiểm thử trước khi lên thật"),
                ],
            ),
            "bang_lo_trinh_90_ngay": [
                {"giai_doan": "Ngày 1–30: Nền tảng & Quy chế bảo mật",
                 "muc_tieu": "Ban hành Quy chế AI 1 trang (4 cấp dữ liệu); cấp tài khoản AI doanh nghiệp cho nhóm nòng cốt; chuẩn hóa sổ tay nội bộ.",
                 "bo_phan": "Ban Giám đốc & Hành chính / IT",
                 "do_luong": "100% nhóm thí điểm ký nắm quy chế; 0 vụ dán dữ liệu mật lên chat cá nhân"},
                {"giai_doan": "Ngày 31–60: 2–3 thử nghiệm nhanh (Đa phương thức / RAG / Dữ liệu)",
                 "muc_tieu": "Dùng Meeting AI tóm tắt họp, soát đối chiếu hợp đồng/báo giá 2 lớp và dựng kho RAG Sổ tay vận hành.",
                 "bo_phan": "Kinh doanh, Vận hành & Kế toán",
                 "do_luong": "Giảm thời gian soát tài liệu & trả lời nội bộ đo thực tế trước–sau"},
                {"giai_doan": "Ngày 61–90: Tự động hóa 1 luồng hoặc dựng 1 công cụ MVP & nhân rộng",
                 "muc_tieu": "Chạy ổn định 1 luồng phân loại email/bản tin sáng (có Audit Log) và 1 công cụ tính báo giá nhanh bằng Vibe Coding.",
                 "bo_phan": "Nhân rộng toàn doanh nghiệp",
                 "do_luong": "Tỷ lệ sử dụng hằng tuần, số lỗi giảm được và đánh giá ROI sau 90 ngày"},
            ],
            "tieu_chi_nghiem_thu": (
                "1. Đúng phạm vi MVP đã chốt: mọi chức năng lõi (tính toán, tìm kiếm, lọc, lưu dữ liệu) chạy khớp kết quả kiểm chứng thủ công.\n"
                "2. An toàn truy cập: mở đường dẫn ứng dụng trên trình duyệt ẩn danh (chưa đăng nhập) bắt buộc bị chặn, tuyệt đối không để chế độ Công khai (Anyone).\n"
                "3. Tách dữ liệu phát triển & vận hành: quá trình viết mã và sửa lỗi với AI chỉ dùng dữ liệu giả lập; có phân quyền đọc/ghi rõ ràng trên tệp dữ liệu nguồn.\n"
                "4. Sẵn sàng vận hành: có cơ chế kiểm tra đầu vào hợp lệ (chặn số âm/trống trường bắt buộc), nhật ký thay đổi và lịch sao lưu dữ liệu định kỳ."
            ),
        },
        rubric=[
            ("Bản đồ AI tạo phần mềm & quản trị", "4", "Phân biệt đúng Chat Coding, Vibe Coding MVP và Coding Agent; nối đủ chốt bảo mật và ROI."),
            ("Bản đồ hành động AI 90 ngày", "3", "Đi từ nền tảng/bảo mật → Quick Wins → tự động hóa/MVP có chỉ số đo lường thực tế."),
            ("4 tiêu chí nghiệm thu", "3", "Đủ chức năng, bảo mật (ẩn danh/phân quyền), dữ liệu giả lập khi dev và sao lưu."),
        ],
        mistakes=[
            ("Muốn làm ngay hệ thống ERP khổng lồ bằng Vibe Coding", "Quá phức tạp, thiếu bảo mật và khó bảo trì", "Nhắc học viên tách rõ phạm vi: Vibe Coding mạnh cho công cụ nhỏ & bản mẫu MVP; hệ thống lõi cần đội IT/đối tác và kiểm thử chặt."),
        ],
        flow=[
            "Mời học viên chốt 1 Quick Win cụ thể sẽ bắt đầu ngay thứ Hai tuần sau và công bố điểm bài kiểm tra tổng kết 18 câu.",
        ],
    ),
}
