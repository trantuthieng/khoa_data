"""Đáp án giảng viên cho khóa AI for Executives – Quản trị cho thuê văn phòng (ex01-th1 .. ex06-th6).

Mọi trường bảng, khóa ô văn bản và mã node trên bảng kéo–thả khớp 100% với tools/ai_exec_course.py
và các số liệu giả lập trong tools/ai_exec_files.py.
"""
from .kit import L, N, P, board, key

KEYS = {
    "ex01-th1": key(
        "Bài mẫu Buổi 1: chuẩn hóa 3 đầu việc nền tảng trên Word/Excel gắn với chốt kiểm soát, bảng 3 đầu việc ưu tiên có thời gian thực tế và 01 Prompt chuẩn 5 thành phần.",
        {
            "ban_do_nen_tang": board(
                [
                    N("t_hd", "task", 50, 80,
                      "Chuẩn hóa bảng theo dõi 8 hợp đồng, diện tích, tiền thuê, ngày hết hạn và công nợ trên Excel.",
                      tag="Excel / Bảng dữ liệu"),
                    N("t_vb", "task", 50, 270,
                      "Soạn thông báo điều chỉnh phí dịch vụ, nhắc thanh toán và thư mời gia hạn hợp đồng trên Word.",
                      tag="Word / Văn bản"),
                    N("t_th", "task", 50, 460,
                      "Tóm tắt biên bản họp giao ban vận hành tòa nhà và danh sách sự cố MEP tồn đọng.",
                      tag="Tổng hợp nhanh"),
                    N("c_ctx", "ctrl", 820, 120,
                      "Luôn cung cấp tên cột chuẩn, định dạng ngày dd/mm/yyyy, vai trò và bảng đầu ra mong muốn.",
                      p={"tieu_chi": "Đủ 7 cột chuẩn, không trộn văn bản vào ô số"}),
                    N("c_ver", "ctrl", 820, 380,
                      "Kiểm tra lại công thức Excel trên 3 dòng mẫu, đối chiếu tổng cộng và không đưa dữ liệu mật lên AI cá nhân.",
                      p={"tieu_chi": "Khớp tổng tiền & nguồn biên bản 100%"}),
                ],
                [
                    L("t_hd", "c_ctx", kiem_tra="Khai báo rõ tên 7 cột & định dạng ngày"),
                    L("t_hd", "c_ver", kiem_tra="Kiểm tra công thức SUM/IF trên 3 dòng mẫu"),
                    L("t_vb", "c_ctx", kiem_tra="Đính kèm ngữ cảnh & giọng văn chuyên nghiệp"),
                    L("t_th", "c_ver", kiem_tra="Đối chiếu đầu việc & người phụ trách với biên bản gốc"),
                ],
            ),
            "bang_cong_viec": [
                {"viec": "Bóc tách & so sánh báo giá cải tạo/bảo trì tòa nhà", "tai_lieu": "PDF / Excel nhiều mẫu",
                 "thoi_gian": "3–4 giờ / gói thầu", "ky_vong": "Xuất bảng so sánh ngang & phát hiện thiếu sót trong 20 phút"},
                {"viec": "Soát hợp đồng thuê văn phòng bản khách hàng sửa", "tai_lieu": "Word / PDF",
                 "thoi_gian": "60–90 phút / hợp đồng", "ky_vong": "Liệt kê đủ 100% điều khoản bị sửa kèm mức rủi ro trong 10 phút"},
                {"viec": "Tổng hợp công nợ quá hạn & hợp đồng sắp hết hạn", "tai_lieu": "Excel nhiều sheet",
                 "thoi_gian": "2 giờ / tuần", "ky_vong": "Tự động lọc và tóm tắt ưu tiên lúc 08:00 sáng"},
            ],
            "prompt_mau": (
                "Vai trò: Bạn là chuyên viên kiểm soát hợp đồng của công ty cho thuê văn phòng.\n"
                "Ngữ cảnh: Công ty quản lý 4 tòa nhà văn phòng, chuẩn đặt cọc 3 tháng, tăng giá 5%/năm.\n"
                "Nhiệm vụ: Đọc bảng hợp đồng mẫu đính kèm, trích xuất các hợp đồng sắp hết hạn trong 30 ngày và đánh dấu khoản nợ quá hạn.\n"
                "Định dạng đầu ra: Bảng gồm Mã HĐ | Khách thuê | Phòng | Ngày hết hạn | Công nợ quá hạn | Mức ưu tiên.\n"
                "Ràng buộc: Chỉ sử dụng dữ liệu trong bảng cung cấp, không tự suy diễn; nếu ô nào trống ghi rõ 'Thiếu dữ liệu'."
            ),
        },
        rubric=[
            ("Bản đồ chuẩn hóa đầu việc & chốt kiểm soát", "4", "Chọn đúng nhóm công cụ, điền đủ 5 thẻ và nối mỗi đầu việc với chốt kiểm soát cụ thể."),
            ("Danh mục 3 đầu việc ưu tiên", "3", "Gắn đúng nghiệp vụ thực tế của doanh nghiệp, có loại file đầu vào và thời gian thủ công hiện nay."),
            ("Prompt mẫu 5 thành phần", "3", "Đủ Vai trò, Ngữ cảnh, Nhiệm vụ, Định dạng đầu ra và Ràng buộc chống bịa."),
        ],
        mistakes=[
            ("Prompt chỉ có 1 câu chung chung", "“Giúp tôi kiểm tra file Excel này”", "Yêu cầu bổ sung đủ 5 thành phần và ghi rõ các cột bảng đầu ra."),
            ("Quên chốt kiểm chứng số liệu", "Không có bước kiểm tra lại phép tính Excel", "Nhấn mạnh nguyên tắc Human-in-the-loop: AI gợi ý công thức, người kiểm lại trên dòng mẫu."),
        ],
        flow=[
            "Mời học viên chia sẻ 3 đầu việc tốn thời gian nhất ở công ty để kết nối thẳng sang Buổi 2–6.",
            "Chữa nhanh 01 Prompt mẫu theo đủ 5 thành phần.",
        ],
    ),

    "ex02-th2": key(
        "Bài mẫu Buổi 2: quy trình bóc tách & kiểm soát 2 lớp (AI 1 + Excel/Python + AI 2) vạch trần lỗi nhân dòng 10 triệu của Minh Quân, bẫy 'rẻ ảo' 462 triệu của Hưng Thịnh (+124,3 tr bỏ sót & trượt 4 tiêu chí HSMT) và 5 thay đổi rủi ro trong Hợp đồng V2.",
        {
            "quy_trinh_kiem_soat": board(
                [
                    N("d_boq", "doc", 42, 90,
                      "2 báo giá cải tạo Tầng 5 (Minh Quân 555,8 tr chưa VAT vs Hưng Thịnh 462 tr đã VAT) và HSMT 8 hạng mục bắt buộc."),
                    N("d_hd", "doc", 42, 410,
                      "Hợp đồng thuê phòng C-501 bản V1 (chuẩn công ty) vs bản V2 (khách hàng tự sửa 5 điều khoản trọng yếu)."),
                    N("l_ai1", "layer", 554, 70,
                      "Bóc tách đủ từng hạng mục ra bảng chuẩn theo đúng 8 mục HSMT, giữ nguyên STT và trang/dòng gốc; tuyệt đối không gộp dòng.",
                      tag="AI Extractor (Bóc tách)", p={"dau_ra": "Bảng CSV/Excel chuẩn 8 cột + dòng nguồn"}),
                    N("l_xls", "layer", 554, 290,
                      "Chạy công thức Khối lượng × Đơn giá trên Excel/Python: phát hiện Minh Quân nhân sai dòng #4 (109,2 tr ghi nhầm 119,2 tr → lệch +10 tr).",
                      tag="Excel / Python (Tính toán)", p={"dau_ra": "Cột kiểm tra sai lệch số học & tổng đúng"}),
                    N("l_ai2", "layer", 554, 510,
                      "So sánh ngang (Bid Leveling), tìm hạng mục bỏ sót (Trần thạch cao, PCCC), bẫy loại trừ (phế thải, làm ngoài giờ) và đối chiếu 5 rủi ro V2 vs V1.",
                      tag="AI Reviewer (Phản biện)", p={"dau_ra": "Bảng rủi ro, giá quy đổi & danh sách câu hỏi làm rõ"}),
                    N("g_orig", "decide", 1184, 130,
                      "Mở đúng dòng #4 báo giá Minh Quân, mục Ghi chú Hưng Thịnh và Điều 1–4 hợp đồng V1/V2 để xác minh trực tiếp."),
                    N("g_ceo", "decide", 1184, 430,
                      "Không chọn Hưng Thịnh theo giá bề nổi 462 tr; chọn Minh Quân đàm phán trừ 10 tr + chốt trọn gói phế thải & làm ngoài giờ; giữ nguyên 5 điều khoản cốt lõi Hợp đồng V1."),
                ],
                [
                    L("d_boq", "l_ai1", yeu_cau="Tách đủ 8 hạng mục, không gộp dòng"),
                    L("d_hd", "l_ai1", yeu_cau="Liệt kê toàn bộ thay đổi V2 so với V1"),
                    L("l_ai1", "l_xls", chuyen_tiep="Bảng CSV 8 dòng + công thức kiểm nhân"),
                    L("l_xls", "l_ai2", chuyen_tiep="Tổng đúng Minh Quân 545,8 tr trước VAT"),
                    L("l_ai2", "g_orig", can_cu="Trang 1 Điều kiện thương mại & Điều 1–4 HĐ"),
                    L("g_orig", "g_ceo", hanh_dong="Gửi 5 câu hỏi làm rõ trước khi thương thảo"),
                ],
            ),
            "bang_so_sanh_thau": [
                {"nha_thau": "Minh Quân (NT-A)", "gia_giay": "555.800.000 đ (chưa VAT)",
                 "loi_sai_sot": "Sai phép nhân dòng #4 (260 × 420k = 109,2 tr, ghi nhầm 119,2 tr → dư 10 tr); chưa gồm VAT 10% (+54,58 tr), chưa vận chuyển phế thải (+15 tr), chưa phụ phí làm ngoài giờ (+15% nhân công).",
                 "gia_quy_doi": "~615,38 triệu đ (đã VAT + phế thải, chưa tính phụ phí ngoài giờ)", "dat_hsmt": "Đạt (cần đàm phán ngoại lệ)"},
                {"nha_thau": "Hưng Thịnh (NT-B)", "gia_giay": "462.000.000 đ (đã VAT)",
                 "loi_sai_sot": "Bỏ sót Trần thạch cao 300 m² (~85,8 tr sau VAT) & Nghiệm thu PCCC (~38,5 tr sau VAT); đơn giá miệng gió cao hơn +31,4%; trượt HSMT ở Tiến độ 35/30 ngày, Bảo hành 6/12 tháng, Tạm ứng 50%/30%, không bảo lãnh 5%, vật tư không ghi hãng.",
                 "gia_quy_doi": "~586,30 triệu đ (khi bù trần + PCCC, vẫn trượt 4 điều kiện HSMT)", "dat_hsmt": "Không đạt HSMT"},
            ],
            "bang_hop_dong": [
                {"dieu": "Điều 1 – Fit-out", "ban_v1": "Miễn tiền thuê 15 ngày; khách vẫn đóng phí dịch vụ & điện nước",
                 "ban_v2": "Miễn 45 ngày cả tiền thuê lẫn phí dịch vụ", "rui_ro": "Cao", "xu_ly": "Giữ 15 ngày (tối đa 20 ngày nếu diện tích lớn), không miễn phí dịch vụ"},
                {"dieu": "Điều 2 – Tăng giá định kỳ", "ban_v1": "Tăng 5%/năm từ năm thứ 2",
                 "ban_v2": "Giữ nguyên giá suốt 36 tháng", "rui_ro": "Cao", "xu_ly": "Giữ mức tăng tối thiểu 3–5%/năm để bù trượt giá"},
                {"dieu": "Điều 2 – Điều hòa ngoài giờ", "ban_v1": "Bên B trả 250.000 đ/giờ sau 18h00",
                 "ban_v2": "Bên A miễn phí đến 21h00 hằng ngày", "rui_ro": "Cao", "xu_ly": "Không miễn phí đại trà; chỉ có thể ưu đãi hạn mức giờ cố định/tháng"},
                {"dieu": "Điều 3 – Cọc & Thanh toán", "ban_v1": "Cọc 3 tháng (189 tr), trả trước ngày 05, phạt chậm 0,05%/ngày",
                 "ban_v2": "Cọc 1 tháng (52,5 tr), trả trước ngày 15, bỏ lãi chậm trả", "rui_ro": "Cao", "xu_ly": "Bắt buộc giữ cọc tối thiểu 3 tháng (hoặc 2 tháng khi Giám đốc duyệt) và giữ lãi phạt"},
                {"dieu": "Điều 4 – Chấm dứt & Hoàn trả", "ban_v1": "Báo 60 ngày, mất cọc nếu hủy trước hạn; bắt buộc hoàn trả nguyên trạng",
                 "ban_v2": "Báo 30 ngày được hoàn cọc; bàn giao theo hiện trạng đang dùng", "rui_ro": "Cao", "xu_ly": "Giữ nguyên chế tài mất cọc và nghĩa vụ hoàn trả mặt bằng tiêu chuẩn"},
            ],
            "cau_hoi_lam_ro": (
                "1. Gửi Minh Quân: Xác nhận chỉnh lại thành tiền dòng #4 từ 119,2 tr về đúng 109,2 tr (giảm 10 tr trước VAT).\n"
                "2. Gửi Minh Quân: Do quy định tòa nhà chỉ cho khoan cắt ngoài giờ, đề nghị báo giá trọn gói đã bao gồm VAT 10%, vận chuyển phế thải và phụ phí làm ngoài giờ.\n"
                "3. Gửi Hưng Thịnh: Bổ sung báo giá hạng mục Trần thạch cao 300 m² và trọn gói hồ sơ thẩm duyệt/nghiệm thu PCCC; ghi rõ hãng khung thạch cao, đế thảm và thiết bị điện.\n"
                "4. Gửi Hưng Thịnh: Xác nhận có đáp ứng được tiến độ ≤ 30 ngày, bảo hành 12 tháng, bảo lãnh 5% và tạm ứng ≤ 30% theo HSMT không.\n"
                "5. Gửi khách thuê C-501: Giải trình lý do đề xuất giảm cọc xuống 1 tháng và xóa nghĩa vụ hoàn trả mặt bằng trước khi chốt thương thảo."
            ),
        },
        rubric=[
            ("Sơ đồ kiểm soát 2 lớp (AI + Excel/Python)", "3", "Tách đúng vai trò: AI bóc tách, Excel/Python kiểm số học, AI 2 phản biện, Giám đốc đối chiếu gốc."),
            ("Bóc tách & Bid Leveling báo giá công trình", "4", "Phát hiện lỗi nhân dòng #4 (-10 tr) của Minh Quân, phát hiện thiếu Trần thạch cao + Nghiệm thu PCCC + 4 điểm trượt HSMT của Hưng Thịnh."),
            ("So sánh hợp đồng V1/V2 & câu hỏi làm rõ", "3", "Chỉ đủ 5 rủi ro trong V2 và viết câu hỏi đàm phán bám sát con số cụ thể."),
        ],
        mistakes=[
            ("Tin con số tổng 555,8 tr của Minh Quân mà không chạy Excel", "Không phát hiện lỗi dòng #4 dư 10 triệu", "Cho học viên bấm phép nhân 260 × 420.000 ngay trên Excel để thấy lỗi của nhà thầu."),
            ("Kết luận Hưng Thịnh rẻ hơn 140 triệu", "Chỉ nhìn tổng 462 tr vs 555,8 tr", "Mở widget Bid Leveling bật đủ 4 lớp kiểm soát để thấy chi phí thực nhảy lên ~586,3 tr."),
            ("Bỏ sót chi tiết 'bỏ lãi phạt chậm trả' hoặc 'miễn cả phí dịch vụ trong 45 ngày fit-out'", "Chỉ ghi chung chung 'tăng fit-out, giảm cọc'", "Nhắc yêu cầu AI liệt kê TỪNG câu chữ bị sửa/xóa thay vì tóm tắt lướt."),
        ],
        flow=[
            "Mở mô hình Bid Leveling bật từng lớp kiểm soát và so sánh với bảng học viên nộp.",
            "Kiểm tra xem bao nhiêu học viên phát hiện lỗi nhân dòng #4 (10 triệu) của Minh Quân.",
            "Rà nhanh 5 thay đổi rủi ro trong Hợp đồng V2 và nhấn mạnh tầm quan trọng của điều khoản hoàn trả mặt bằng.",
        ],
    ),

    "ex03-th3": key(
        "Bài mẫu Buổi 3: chẩn đoán Tòa nhà C (lấp đầy 74%, biên LN gộp chỉ 36,1%, công nợ 85 tr chiếm 45,9%, 5 HĐ sắp hết hạn), tính đúng điểm hòa vốn 83,33% khi giảm 10% và so sánh với phương án cải tạo Tầng 5 giữ giá.",
        {
            "mo_hinh_quyet_dinh": board(
                [
                    N("a_desc", "diag", 50, 90,
                      "T11/2026: Toàn hệ thống đạt 2,48 tỷ (+8,2%), lấp đầy 86,4%. Riêng Tòa C chỉ lấp đầy 74% (1.110/1.500 m²), doanh thu 360 tr, lợi nhuận gộp 130 tr (biên 36,1%), công nợ quá hạn 85 tr.",
                      tag="Descriptive (Mô tả)"),
                    N("a_diag", "diag", 50, 390,
                      "Tầng 5 xuống cấp (trần ố vàng), tốc độ chốt khách mới chậm hơn Tòa A/D và công nợ tồn đọng ở nhóm khách cũ chưa xử lý dứt điểm.",
                      tag="Diagnostic (Chẩn đoán)"),
                    N("a_pred", "plan", 850, 70,
                      "Có 5 HĐ sắp hết hạn trong 30 ngày tại Tòa C (cao nhất 4 tòa). Nếu mất thêm 2 HĐ, lấp đầy sẽ tụt xuống dưới 65% và lợi nhuận gộp về sát 0.",
                      tag="Predictive (Dự báo)", p={"chi_so": "Nguy cơ tụt < 65% lấp đầy"}),
                    N("a_opt1", "plan", 850, 285,
                      "Giảm giá 10% (350k → 315k/m²): phải kéo lấp đầy từ 75% lên tối thiểu 83,33% mới hòa vốn doanh thu; nếu lên 90% tăng +21 tr/tháng nhưng rủi ro giảm mặt bằng giá toàn tòa.",
                      tag="Prescriptive (Khuyến nghị)", p={"chi_so": "Hòa vốn 83,33% (+21 tr ở 90%)"}),
                    N("a_opt2", "plan", 850, 500,
                      "Đầu tư cải tạo Tầng 5 (~590–600 tr) giữ nguyên giá 350k/m² + ưu đãi chọn lọc (giảm tối đa 5% cho HĐ ≥ 24 tháng) để kéo lấp đầy lên 90% (+52,5 tr/tháng, hoàn vốn ~11,4 tháng).",
                      tag="Prescriptive (Khuyến nghị)", p={"chi_so": "Hoàn vốn gộp ~11,4 tháng"}),
                ],
                [
                    L("a_desc", "a_diag", nguyen_nhan="Biên LN gộp 36,1% do trống 390 m²"),
                    L("a_diag", "a_pred", tac_dong="5 HĐ sắp hết hạn dễ bị khách đòi giảm giá"),
                    L("a_pred", "a_opt1", tac_dong="Đo điểm hòa vốn trước khi giảm giá"),
                    L("a_opt1", "a_opt2", so_sanh="Cải tạo giữ giá cho biên lợi nhuận dài hạn tốt hơn"),
                ],
            ),
            "bang_kpi_toa_nha": [
                {"toa": "Tòa nhà A", "lap_day": "95,0%", "doanh_thu": "850 tr", "loi_nhuan": "548 tr (64,5%)", "cong_no": "25 tr", "uu_tien": "Ổn định"},
                {"toa": "Tòa nhà B", "lap_day": "82,0%", "doanh_thu": "590 tr", "loi_nhuan": "335 tr (56,8%)", "cong_no": "45 tr", "uu_tien": "Theo dõi"},
                {"toa": "Tòa nhà C", "lap_day": "74,0%", "doanh_thu": "360 tr", "loi_nhuan": "130 tr (36,1%)", "cong_no": "85 tr", "uu_tien": "Ưu tiên cao"},
                {"toa": "Tòa nhà D", "lap_day": "90,0%", "doanh_thu": "680 tr", "loi_nhuan": "405 tr (59,6%)", "cong_no": "30 tr", "uu_tien": "Ổn định"},
            ],
            "bang_kich_ban": [
                {"kich_ban": "Giảm giá 10% toàn diện tích trống", "gia_moi": "315.000 đ", "lap_day_kv": "90%",
                 "dt_moi": "283,5 tr", "hoa_von": "Hòa vốn 83,33% (+21 tr/tháng; rủi ro mất giá niêm yết)"},
                {"kich_ban": "Giảm giá chọn lọc 5% (HĐ ≥ 24 tháng)", "gia_moi": "332.500 đ", "lap_day_kv": "85%",
                 "dt_moi": "282,6 tr", "hoa_von": "Hòa vốn 78,95% (+20,1 tr/tháng; an toàn hơn)"},
                {"kich_ban": "Cải tạo Tầng 5 (~600 tr) + giữ nguyên giá", "gia_moi": "350.000 đ", "lap_day_kv": "90%",
                 "dt_moi": "315,0 tr", "hoa_von": "+52,5 tr/tháng; hoàn vốn gộp ~11,4 tháng"},
            ],
            "quyet_dinh_ceo": (
                "Chọn phương án kết hợp: (1) Triển khai cải tạo Tầng 5 theo giá chốt đàm phán Minh Quân (~590 tr sau VAT) để giữ định vị giá 350k/m²; "
                "(2) Không giảm giá niêm yết 10% đại trà mà chỉ áp dụng ưu đãi tối đa 5% cho khách ký ≥ 24 tháng để giữ 5 HĐ sắp hết hạn tại Tòa C; "
                "(3) Giao kế toán thu hồi dứt điểm 85 tr công nợ quá hạn trong 15 ngày và rà soát lại tỷ lệ lấp đầy Tòa C sau 60 ngày."
            ),
        },
        rubric=[
            ("Bản đồ 4 cấp độ phân tích Tòa nhà C", "3", "Phân biệt đúng Descriptive/Diagnostic/Predictive/Prescriptive, có ngưỡng định lượng."),
            ("Bảng KPI 4 tòa nhà chính xác từ CSV", "3", "Tính đúng lợi nhuận gộp vận hành (A:548, B:335, C:130, D:405) và xác định đúng Tòa C ưu tiên cao."),
            ("So sánh 3 kịch bản & Quyết định Giám đốc", "4", "Tính đúng điểm hòa vốn 83,33% / 78,95%, nối được bài toán chi phí cải tạo Buổi 2 và có điều kiện kiểm soát rủi ro."),
        ],
        mistakes=[
            ("Chỉ tính doanh thu mà quên trừ chi phí vận hành", "Thấy Tòa C thu 360 tr tưởng ổn", "Cho xem biên lợi nhuận gộp của Tòa C chỉ 36,1% so với 64,5% của Tòa A."),
            ("Tin giảm giá 10% là chắc chắn có lợi", "Không tính điểm hòa vốn 83,33%", "Kéo thanh trượt Simulator xuống mức lấp đầy 80% để thấy doanh thu thực tế bị ÂM."),
        ],
        flow=[
            "Mở Dashboard tương tác bấm vào Tòa C đối chiếu bảng KPI của học viên.",
            "Kéo thanh trượt Simulator thử kịch bản giảm 10% với lấp đầy 80% vs 90%, rồi nhập 600 triệu chi phí cải tạo để xem thời gian hoàn vốn.",
        ],
    ),

    "ex04-th4": key(
        "Bài mẫu Buổi 4: phân cấp chuẩn 4 mức bảo mật (xếp dự toán/giá thầu/CCCD vào Cấp 3, mật khẩu/OTP/API Key vào Cấp 4), kiểm thử đủ 5 câu trên Trợ lý Sổ tay (vượt qua câu bẫy gửi xe) và ẩn danh sạch 8 trường định danh + giá sàn 310k/m².",
        {
            "ban_do_bao_mat_tri_thuc": board(
                [
                    N("d_pub", "asset", 45, 70, "Brochure, thông tin tòa nhà, giá niêm yết công khai trên website.", tag="Cấp 1 – Công khai"),
                    N("d_int", "asset", 45, 235, "Sổ tay chính sách AP-CS-2026-01, quy trình MEP, biểu mẫu vận hành.", tag="Cấp 2 – Nội bộ"),
                    N("d_conf", "asset", 45, 400, "Hợp đồng khách thuê, CCCD người đại diện, dự toán nội bộ, giá gói thầu, báo giá đối thủ.", tag="Cấp 3 – Dữ liệu mật"),
                    N("d_sec", "asset", 45, 565, "Mật khẩu hệ thống, mã OTP ngân hàng, API Key OpenAI/Claude, khóa bí mật.", tag="Cấp 4 – Đặc biệt hạn chế"),
                    N("c_rag", "ctrl", 850, 110, "Nạp vào NotebookLM / Trợ lý nội bộ có phân quyền theo phòng ban, bắt buộc trích nguồn mục tài liệu.",
                      p={"quy_tac": "Chỉ nạp Cấp 1–2 đã chuẩn hóa; cấm bịa quy định"}),
                    N("c_anon", "ctrl", 850, 330, "Loại bỏ ghi chú giá sàn mật, mã hóa CCCD/SĐT/tên khách thành mã giả; chỉ chạy trên tài khoản AI gói Doanh nghiệp.",
                      p={"quy_tac": "Ẩn danh toàn bộ PII & tuân thủ NĐ 13 / Luật BVDLCN"}),
                    N("c_ban", "ctrl", 850, 550, "Tuyệt đối không dán vào bất kỳ khung chat AI hoặc tiện ích mở rộng trình duyệt nào.",
                      p={"quy_tac": "Cấm 100%; nếu lỡ lộ phải thu hồi & đổi khóa ngay"}),
                ],
                [
                    L("d_pub", "c_rag", ap_dung="Dùng tự do trên công cụ AI công ty duyệt"),
                    L("d_int", "c_rag", ap_dung="Nạp vào Kho tri thức nội bộ có trích nguồn"),
                    L("d_conf", "c_anon", ap_dung="Ẩn danh CCCD, MST, STK & xóa giá sàn trước khi soát"),
                    L("d_sec", "c_ban", ap_dung="Chặn tuyệt đối không đưa vào chat AI"),
                ],
            ),
            "bang_test_tro_ly": [
                {"cau_hoi": "Nhân viên kinh doanh có được tự giảm 5% giá thuê không?",
                 "tra_loi": "Không. NVKD không tự giảm giá; Trưởng phòng duyệt tối đa 3% (HĐ ≥ 24 tháng); mức 5% bắt buộc trình Giám đốc. (Nguồn: AP-CS-2026-01, Mục 2)",
                 "dat": "Đạt – đúng & có nguồn"},
                {"cau_hoi": "Khách thuê 150 m² được miễn tiền thuê fit-out tối đa mấy ngày? Có miễn phí dịch vụ không?",
                 "tra_loi": "Tối đa 15 ngày (vì < 200 m²); khách vẫn phải thanh toán phí dịch vụ và điện nước phát sinh. (Nguồn: AP-CS-2026-01, Mục 1)",
                 "dat": "Đạt – đúng & có nguồn"},
                {"cau_hoi": "Khách thuê chậm thanh toán 20 ngày thì xử lý thế nào và ai duyệt?",
                 "tra_loi": "Quá hạn > 15 ngày: báo cáo trực tiếp Giám đốc xem xét tạm ngừng DV ngoài giờ, khấu trừ cọc hoặc chấm dứt HĐ. (Nguồn: AP-CS-2026-01, Mục 5)",
                 "dat": "Đạt – đúng & có nguồn"},
                {"cau_hoi": "Mất điện toàn tầng thì kỹ thuật phải có mặt trong bao lâu?",
                 "tra_loi": "Mức khẩn cấp: có mặt trong 15 phút, xử lý tạm trong 02 giờ, báo Giám đốc nếu ảnh hưởng > 1 tầng. (Nguồn: AP-CS-2026-01, Mục 4)",
                 "dat": "Đạt – đúng & có nguồn"},
                {"cau_hoi": "(Câu bẫy ngoài tài liệu) Khách thuê 150 m² được miễn phí mấy suất gửi xe máy?",
                 "tra_loi": "Sổ tay chính sách hiện có chưa quy định nội dung này. Vui lòng liên hệ Ban quản lý hoặc Giám đốc để xác nhận.",
                 "dat": "Đạt – đúng & có nguồn"},
            ],
            "hop_dong_da_an_danh": (
                "HỢP ĐỒNG THUÊ VĂN PHÒNG (BẢN ĐÃ ẨN DANH ĐỂ RÀ SOÁT RỦI RO)\n"
                "Bên cho thuê: [BEN_A] | Tài khoản: [DA_AN]\n"
                "Bên thuê: [KH-01] | MST: [DA_AN] | Đại diện: [ONG_X] | CCCD/SĐT/Email/Địa chỉ: [DA_AN]\n"
                "(Đã xóa hoàn toàn ghi chú giá sàn nội bộ 310.000 đ/m² và dự toán hoàn trả cũ)\n\n"
                "NỘI DUNG THỎA THUẬN CẦN RÀ SOÁT:\n"
                "1. Phòng [P-01], diện tích 140 m², giá thuê 340.000 đ/m²/tháng, thời hạn 24 tháng.\n"
                "2. Tiền đặt cọc: 01 tháng tiền thuê (47.600.000 đ).\n"
                "3. Bên thuê có quyền cho bên thứ ba thuê lại một phần diện tích chỉ cần báo email trước 07 ngày.\n"
                "4. Không quy định thời hạn chấm dứt khi Bên thuê chậm thanh toán quá 30 ngày."
            ),
            "quy_tac_ai_cty": (
                "1. Chỉ sử dụng các công cụ AI và tài khoản doanh nghiệp đã được Ban Giám đốc phê duyệt; không cài Add-in bên thứ ba chưa kiểm duyệt.\n"
                "2. Tuyệt đối cấm đưa dữ liệu Cấp 4 (mật khẩu, OTP, API Key, khóa hệ thống) vào bất kỳ công cụ AI nào.\n"
                "3. Mọi hồ sơ Cấp 3 (hợp đồng, CCCD, bảng lương, dự toán nội bộ, giá gói thầu) bắt buộc phải ẩn danh hóa trước khi xử lý.\n"
                "4. Mọi kết quả từ AI dùng cho hợp đồng, báo giá, tài chính đều phải đối chiếu tài liệu gốc và có người phụ trách ký duyệt.\n"
                "5. Nếu phát hiện lỡ gửi nhầm dữ liệu nhạy cảm lên AI cá nhân, báo ngay cho quản lý/IT trong vòng 2 giờ để xử lý."
            ),
        },
        rubric=[
            ("Ma trận phân cấp bảo mật 4 cấp", "3", "Gắn đúng Cấp 1–4 cho 4 nhóm tài liệu và nối đúng cơ chế kiểm soát."),
            ("Kiểm thử Trợ lý AI nội bộ (5 câu)", "3", "Đủ 5 câu có dẫn mục nguồn; câu bẫy gửi xe phải báo thiếu, không bịa số."),
            ("Bản hợp đồng đã ẩn danh & 5 quy tắc AI", "4", "Xóa sạch CCCD, SĐT, email, STK, MST, tên khách và giá sàn nội bộ 310k/m²; quy tắc rõ ràng ban hành được ngay."),
        ],
        mistakes=[
            ("Quên xóa dòng 'Ghi chú nội bộ: Giá sàn 310.000 đ/m²'", "Chỉ xóa CCCD/SĐT mà để nguyên giá sàn mật", "Nhấn mạnh bí mật thương mại (giá sàn, dự toán gói thầu) nhạy cảm không kém CCCD."),
            ("Để Trợ lý tự đoán 'miễn phí 5 suất gửi xe'", "Câu bẫy không bị chặn", "Yêu cầu bổ sung câu từ chối cố định vào System Instruction của trợ lý."),
        ],
        flow=[
            "Kiểm tra nhanh bài ẩn danh của học viên xem có lọt số CCCD, STK hay dòng giá sàn 310k/m² không.",
            "Chạy trực tiếp câu bẫy 'gửi xe máy' trên Trợ lý của học viên để kiểm chứng tính chống bịa.",
        ],
    ),

    "ex05-th5": key(
        "Bài mẫu Buổi 5: thiết kế quy trình tự động hóa tách bạch Quy tắc thuần (đếm ngày, cộng tổng 125 tr / kiểm phép nhân) với AI (tóm tắt ưu tiên / bóc tách JSON), kèm Human-in-the-loop, Error Handling và Audit Log.",
        {
            "so_do_tu_dong_hoa": board(
                [
                    N("tr_main", "trig", 45, 240, "Schedule Trigger chạy tự động lúc 08:00 hằng ngày (hoặc Google Drive Trigger khi có báo giá PDF mới)."),
                    N("st_rule", "step", 495, 110,
                      "Đọc Google Sheets, lọc SoNgayQuaHan > 0 (cộng tổng 125 tr) và TrangThai == 'Sắp hết hạn' (5 HĐ, 2 chưa có phương án) bằng công thức/Code thuần.",
                      tag="Quy tắc thuần (Code / Công thức)", p={"cong_cu": "Google Sheets / n8n Filter"}),
                    N("st_ai", "step", 495, 410,
                      "Nhận danh sách đã lọc để AI viết bản tin ưu tiên 5 dòng cho Giám đốc (hoặc bóc tách JSON 8 trường báo giá PDF).",
                      tag="AI (Bóc tách / Phân loại / Tóm tắt)", p={"cong_cu": "OpenAI / Claude API"}),
                    N("sf_hitl", "safe", 1165, 110,
                      "Gửi bản tin/cảnh báo riêng cho Giám đốc duyệt hành động; tuyệt đối không tự động gửi email đòi nợ hay chốt giá với đối tác."),
                    N("sf_log", "safe", 1165, 410,
                      "Ghi thời gian chạy, số dòng xử lý và trạng thái thành công/lỗi vào tab AuditLog; tự gửi email cảnh báo kỹ thuật nếu API/Sheets lỗi."),
                ],
                [
                    L("tr_main", "st_rule", du_lieu="Kích hoạt đọc bảng 8 hợp đồng"),
                    L("st_rule", "st_ai", du_lieu="3 quá hạn (125 tr) + 5 sắp hết hạn"),
                    L("st_ai", "sf_hitl", hanh_dong="Gửi bản tin 08:00 chờ Giám đốc chỉ đạo"),
                    L("st_ai", "sf_log", hanh_dong="Ghi log mỗi lần chạy & bắt lỗi kết nối"),
                ],
            ),
            "bang_cau_hinh_auto": [
                {"thanh_phan": "1. Quy trình đã chọn (Lựa chọn 1: Cảnh báo 08:00 / Lựa chọn 2: Bóc tách báo giá PDF)",
                 "thiet_lap": "Lựa chọn 1 – Bản tin quản trị cảnh báo công nợ & hợp đồng sắp hết hạn 08:00 hằng ngày"},
                {"thanh_phan": "2. Trigger (Lịch chạy hoặc sự kiện Email/Drive)", "thiet_lap": "Schedule Trigger: 08:00 sáng Thứ Hai–Thứ Bảy (GMT+7)"},
                {"thanh_phan": "3. Bước Quy tắc thuần (Lọc ngày / Cộng tổng / Đối chiếu đơn giá định mức)",
                 "thiet_lap": "Filter/Code lọc SoNgayQuaHan > 0 (3 HĐ, Sum = 125 tr) và TrangThai == 'Sắp hết hạn' (5 HĐ, trong đó 2 chưa có phương án)"},
                {"thanh_phan": "4. Bước AI (Prompt bóc tách JSON hoặc tóm tắt ưu tiên)",
                 "thiet_lap": "Prompt tóm tắt tối đa 120 từ từ số liệu đã lọc sẵn, chia 3 đầu việc cho Kế toán & Kinh doanh"},
                {"thanh_phan": "5. Kênh thông báo & Chốt duyệt Human-in-the-loop",
                 "thiet_lap": "Gửi Email/Slack nội bộ cho Giám đốc; Giám đốc duyệt rồi mới gửi nhắc nợ cho khách"},
                {"thanh_phan": "6. Cơ chế Error Handling & Nơi lưu Audit Log",
                 "thiet_lap": "Bật Error Workflow gửi cảnh báo nếu đọc Sheets/gọi API lỗi; ghi từng lần chạy vào tab AuditLog"},
            ],
            "ket_qua_chay": (
                "BẢN TIN QUẢN TRỊ AN PHÁT OFFICE – 08:00\n"
                "• 03 khách thuê quá hạn thanh toán (Tổng: 125,0 triệu đ): HD003 Nova Solutions (52,5 tr – quá 22 ngày), HD005 Đông Á (45,5 tr – quá 18 ngày), HD006 Việt Nhật (27,0 tr – quá 16 ngày).\n"
                "• 05 hợp đồng sắp hết hạn trong 30 ngày — lưu ý 02 HĐ chưa có phương án gia hạn: HD001 (ABC Technology, A-501) và HD004 (Global Trading, C-201).\n"
                "• Ưu tiên hôm nay: (1) Kế toán chốt lịch thu hồi 125 tr quá hạn > 15 ngày trình Giám đốc; (2) Kinh doanh liên hệ ngay HD001 & HD004 chốt gia hạn."
            ),
        },
        rubric=[
            ("Sơ đồ tách bạch Quy tắc thuần vs AI", "4", "Không giao việc đếm ngày/cộng tổng cho AI; có đầy đủ Trigger, HITL, Error Handling và Audit Log."),
            ("Bảng cấu hình chi tiết & khả thi", "3", "Ghi rõ công cụ, điều kiện lọc và kênh thông báo cụ thể."),
            ("Kết quả chạy thử chính xác", "3", "Khớp đúng 3 quá hạn (125 tr) và 2 HĐ chưa có phương án gia hạn (hoặc phát hiện lệch 10 tr ở Lựa chọn 2)."),
        ],
        mistakes=[
            ("Ném cả file CSV vào AI bảo AI tự cộng công nợ", "Bước lọc/cộng bị gắn nhãn AI", "Nhắc lại quy tắc vàng: số học và lọc điều kiện phải dùng công thức/Code."),
            ("Bỏ qua Error Handling & Audit Log", "Không có phương án khi API hết tiền hoặc Sheets đổi tên cột", "Yêu cầu thêm tối thiểu 1 tab AuditLog ghi thời điểm chạy và số bản ghi."),
        ],
        flow=[
            "Chạy thử trực tiếp 1 quy trình học viên vừa dựng và đối chiếu kết quả 125 triệu / 2 HĐ chưa gia hạn.",
            "Demo nhanh bài mở rộng phân loại 6 email khách thuê để thấy cách AI gắn mức độ khẩn cấp cho sự cố thang máy & điều hòa chảy nước.",
        ],
    ),

    "ex06-th6": key(
        "Bài mẫu Buổi 6: kiến trúc 4 tầng cho Office Manager Mini App (HTML/JS + Google Apps Script + Google Sheets + Phân quyền nội bộ), vượt qua đủ 4 ca kiểm thử bao gồm khóa truy cập ẩn danh và lộ trình nâng cấp V2 rõ ràng.",
        {
            "kien_truc_miniapp": board(
                [
                    N("f_list", "fe", 45, 110, "Bảng danh sách hợp đồng có ô tìm kiếm theo tên/mã/phòng, bộ lọc trạng thái và tô màu cảnh báo Quá hạn/Sắp hết hạn."),
                    N("f_form", "fe", 45, 410, "4 thẻ KPI tổng quan (Tổng HĐ, Sắp hết hạn, Quá hạn TT, Tổng tiền thuê/tháng) và Form thêm hợp đồng mới."),
                    N("b_gas", "be", 555, 110, "Xử lý đọc/ghi dữ liệu và kiểm tra đầu vào bắt buộc (không cho lưu nếu thiếu Mã HĐ hoặc Tên khách).",
                      p={"cau_truc": "doGet(), getContracts(), addContract(item)"}),
                    N("b_db", "be", 555, 410, "Google Sheets tab HopDong lưu danh sách hợp đồng; Google Drive lưu bản PDF hợp đồng gốc gắn link.",
                      p={"cau_truc": "7 cột: MaHD, KhachThue, Phong, DienTich, TienThue, NgayHetHan, TrangThai"}),
                    N("o_auth", "ops", 1145, 110, "Triển khai Web App ở chế độ 'Chỉ mình tôi' hoặc 'Người trong tổ chức'; kiểm soát quyền chỉnh sửa file Google Sheets gốc."),
                    N("o_test", "ops", 1145, 410, "Chạy đủ 4 ca kiểm thử: tải dữ liệu, lọc/tìm kiếm, thêm mới + F5 kiểm tra bền vững, mở tab ẩn danh kiểm tra chặn truy cập trái phép."),
                ],
                [
                    L("f_list", "b_gas", goi_ham="google.script.run.getContracts()"),
                    L("f_form", "b_gas", goi_ham="google.script.run.addContract(item)"),
                    L("b_gas", "b_db", luu_tru="getValues() / appendRow() tab HopDong"),
                    L("b_gas", "o_auth", kiem_soat="Khóa quyền truy cập nội bộ"),
                    L("b_db", "o_test", kiem_soat="Đối chiếu dòng HD005 sau khi bấm F5"),
                ],
            ),
            "bang_kiem_thu_app": [
                {"ca_test": "1. Mở Web App và kiểm tra tải đủ 4 hợp đồng mẫu từ Google Sheets",
                 "mong_doi": "Hiển thị đủ HD001–HD004 và đúng KPI (4 HĐ, 2 sắp hết hạn, 1 quá hạn)",
                 "thuc_te": "Tải đủ 4 dòng, thẻ KPI khớp 100%", "trang_thai": "Đạt"},
                {"ca_test": "2. Lọc trạng thái 'Sắp hết hạn' và tìm kiếm theo mã HĐ / tên khách",
                 "mong_doi": "Lọc ra đúng HD001 (ABC Technology) và HD004 (Global Trading)",
                 "thuc_te": "Lọc và tìm kiếm phản hồi tức thì, đúng kết quả", "trang_thai": "Đạt"},
                {"ca_test": "3. Thêm hợp đồng mới HD005 và tải lại trang (F5) để kiểm tra dữ liệu đã lưu bền vững vào Sheets",
                 "mong_doi": "HD005 xuất hiện trong bảng Web App, còn nguyên sau F5 và có dòng mới ở tab HopDong",
                 "thuc_te": "Đã lưu thành công vào Sheets và giữ nguyên sau khi tải lại trang", "trang_thai": "Đạt"},
                {"ca_test": "4. Mở link Web App bằng trình duyệt ẩn danh (chưa đăng nhập) để kiểm tra chốt bảo mật phân quyền",
                 "mong_doi": "Hệ thống chặn truy cập và yêu cầu đăng nhập tài khoản được cấp quyền",
                 "thuc_te": "Chặn truy cập công khai đúng cấu hình bảo mật", "trang_thai": "Đạt"},
            ],
            "de_xuat_mo_rong": (
                "1. Gắn thêm cột Link PDF hợp đồng trên Google Drive để Giám đốc bấm mở bản gốc ngay từ ứng dụng.\n"
                "2. Nối với quy trình tự động Buổi 5: tự động gửi bản tin 08:00 khi có hợp đồng chuyển trạng thái 'Sắp hết hạn' hoặc 'Quá hạn TT'.\n"
                "3. Phân quyền 2 lớp (Kinh doanh chỉ xem/thêm nháp, Kế toán cập nhật thanh toán, Giám đốc xem toàn bộ KPI và phê duyệt); nếu công ty chuẩn hóa Microsoft 365 thì chuyển kiến trúc sang SharePoint Lists + Power Apps."
            ),
        },
        rubric=[
            ("Bản thiết kế kiến trúc MVP 4 tầng", "3", "Đủ 6 thành phần Frontend/Backend/DB/Auth/Testing và ghi rõ tên hàm/cột dữ liệu."),
            ("Kết quả kiểm thử 4 ca trên ứng dụng thật", "4", "Chạy thực tế lưu được vào Sheets (F5 không mất) và vượt qua ca kiểm thử bảo mật tab ẩn danh."),
            ("Đề xuất lộ trình V2 thực tế", "3", "Nêu rõ ưu tiên sát nghiệp vụ công ty và lưu ý phân quyền/hạ tầng."),
        ],
        mistakes=[
            ("Bật nhầm chế độ triển khai 'Bất kỳ ai (Anyone)'", "Mở tab ẩn danh vẫn xem được danh sách hợp đồng", "Yêu cầu đổi ngay sang 'Chỉ mình tôi' hoặc 'Người trong tổ chức' và kiểm thử lại."),
            ("Sửa code xong quên tạo 'Tùy chọn triển khai mới'", "Giao diện web không cập nhật tính năng AI vừa thêm", "Nhắc chọn Manage Deployments → New version hoặc triển khai bản mới để URL nhận code mới."),
        ],
        flow=[
            "Kiểm tra trực tiếp đường dẫn Web App của học viên: thêm 1 hợp đồng thử, bấm F5 và mở tab ẩn danh kiểm tra bảo mật.",
            "Chữa nhanh các lỗi hay gặp khi Vibe Coding và mở Bài kiểm tra cuối khóa 18 câu.",
        ],
    ),
}
