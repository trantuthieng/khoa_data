"""Bộ tài liệu mẫu ĐỘC LẬP minh họa năng lực AI cho khóa AI for Executives.

Mỗi tệp là một ví dụ ngắn, rời rạc gắn với bối cảnh quen thuộc của doanh nghiệp cho thuê văn phòng / BĐS
để minh họa "AI làm được gì" ở từng buổi — không ghép thành một cốt truyện dự án xuyên suốt.

File được sinh vào app/static/labs/exec/ khi chạy tools/ai_exec_course.py.
"""
import csv
import io
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "app" / "static" / "labs" / "exec"
URL = "/static/labs/exec/"


# ================================================================ Buổi 1 – Bản chất & Điều khiển AI

MAU_GHI_CHU_THONG_BAO = """# GHI CHÚ NHANH (DÙNG MINH HỌA BUỔI 1 – CHUYỂN ĐỔI NGỮ CẢNH & GIỌNG VĂN)
(Tài liệu minh họa độc lập)

- Thứ Bảy tuần tới (14/11), tòa nhà bảo trì định kỳ hệ thống máy phát điện dự phòng.
- Thời gian tạm ngắt điện thử tải: từ 08h00 đến 10h30 sáng.
- Thang máy khu vực chính tạm dừng trong 20 phút đầu để kiểm tra chuyển nguồn.
- Khách thuê nào có máy chủ (server) hoặc làm việc cuối tuần vui lòng chủ động sao lưu dữ liệu trước tối thứ Sáu.
- Liên hệ hỗ trợ kỹ thuật trực 24/7: Hotline nội bộ 1900-0000 (số giả lập).
"""


# ================================================================ Buổi 2 – AI Đa phương thức & Xử lý tài liệu

MAU_BAO_GIA_SUA_CHUA = """# MẪU BÁO GIÁ BẢO TRÌ ĐIỀU HÒA (MINH HỌA BUỔI 2 – BÓC TÁCH & KIỂM SỐ HỌC)
Đơn vị báo giá: Công ty Kỹ thuật Lạnh Mẫu (Giả lập) | Ngày: 05/11/2026

STT | Hạng mục công việc                          | ĐVT  | KL | Đơn giá (đ) | Thành tiền (đ)
----|---------------------------------------------|------|----|-------------|---------------
1   | Vệ sinh dàn lạnh FCU khu vực văn phòng      | máy  | 24 |     450.000 |     10.800.000
2   | Kiểm tra áp suất gas và bổ sung gas R410A   | gói  |  1 |   8.500.000 |      8.500.000
3   | Vệ sinh, cân chỉnh cụm AHU trung tâm        | máy  | 12 |   1.800.000 |     25.600.000
4   | Thay lọc gió thô và khử khuẩn đường ống     | bộ   | 12 |     650.000 |      7.800.000
5   | Kiểm tra tủ điện điều khiển & chạy thử tải  | gói  |  1 |   4.500.000 |      4.500.000
----------------------------------------------------------------------------------------------
TỔNG CỘNG (CHƯA BAO GỒM VAT):                                                       57.200.000 đ

Ghi chú ở cuối trang:
- Đơn giá trên chưa bao gồm thuế VAT 10%.
- Chưa bao gồm vật tư linh kiện thay thế nếu phát hiện hư hỏng khi tháo máy.
- Thời gian bảo hành vệ sinh: 03 tháng; thi công ngoài giờ hành chính cộng thêm 15% nhân công.
"""

MAU_HOP_DONG_BAN_GOC = """# DỰ THẢO HỢP ĐỒNG THUÊ VĂN PHÒNG – BẢN GỐC (MINH HỌA BUỔI 2)
(Trích 5 điều khoản chính – dữ liệu giả lập)

Điều 1. Thời hạn thuê & Miễn tiền thuê thi công (Fit-out)
- Thời hạn thuê: 36 tháng.
- Bên cho thuê hỗ trợ miễn tiền thuê 15 ngày để thi công nội thất; trong thời gian này Bên thuê vẫn thanh toán phí dịch vụ và điện nước tiêu thụ thực tế.

Điều 2. Giá thuê & Điều chỉnh giá
- Giá thuê: 340.000 đ/m²/tháng (chưa VAT); phí dịch vụ: 65.000 đ/m²/tháng.
- Từ năm thứ hai trở đi, giá thuê được điều chỉnh tăng 5%/năm.

Điều 3. Phí điều hòa ngoài giờ
- Giờ làm việc tiêu chuẩn: 08h00–18h00 (Thứ Hai–Thứ Sáu) và 08h00–12h00 (Thứ Bảy).
- Sử dụng điều hòa ngoài giờ tính phí 220.000 đ/giờ.

Điều 4. Đặt cọc & Thanh toán
- Bên thuê đặt cọc 03 tháng tiền thuê và phí dịch vụ trong vòng 05 ngày làm việc kể từ ngày ký hợp đồng.
- Thanh toán định kỳ theo quý trước ngày 05 đầu quý; chậm thanh toán chịu lãi phạt 0,05%/ngày.

Điều 5. Chấm dứt trước hạn & Hoàn trả mặt bằng
- Nếu Bên thuê chấm dứt trước hạn phải báo trước 60 ngày và không được hoàn lại tiền đặt cọc.
- Khi hết hạn thuê, Bên thuê hoàn trả mặt bằng nguyên trạng ban đầu (tháo dỡ vách ngăn lắp thêm).
"""

MAU_HOP_DONG_BAN_SUA = """# DỰ THẢO HỢP ĐỒNG THUÊ VĂN PHÒNG – BẢN ĐỐI TÁC SỬA (MINH HỌA BUỔI 2)
(Trích 5 điều khoản chính – dữ liệu giả lập)

Điều 1. Thời hạn thuê & Miễn tiền thuê thi công (Fit-out)
- Thời hạn thuê: 36 tháng.
- Bên cho thuê hỗ trợ miễn tiền thuê và phí dịch vụ 45 ngày để thi công nội thất; Bên thuê chỉ thanh toán điện nước tiêu thụ thực tế.

Điều 2. Giá thuê & Điều chỉnh giá
- Giá thuê: 340.000 đ/m²/tháng (chưa VAT); phí dịch vụ: 65.000 đ/m²/tháng.
- Giá thuê được giữ cố định trong suốt 36 tháng thời hạn hợp đồng.

Điều 3. Phí điều hòa ngoài giờ
- Giờ làm việc tiêu chuẩn: 08h00–18h00 (Thứ Hai–Thứ Sáu) và 08h00–12h00 (Thứ Bảy).
- Bên cho thuê hỗ trợ miễn phí điều hòa ngoài giờ đến 21h00 các ngày trong tuần.

Điều 4. Đặt cọc & Thanh toán
- Bên thuê đặt cọc 01 tháng tiền thuê (không gồm phí dịch vụ), thanh toán tại thời điểm nhận bàn giao mặt bằng.
- Thanh toán định kỳ theo quý trước ngày 15 đầu quý.

Điều 5. Chấm dứt trước hạn & Hoàn trả mặt bằng
- Nếu Bên thuê chấm dứt trước hạn phải báo trước 30 ngày và được hoàn lại tiền đặt cọc sau khi đối trừ công nợ.
- Khi hết hạn thuê, Bên thuê bàn giao mặt bằng theo hiện trạng đang sử dụng.
"""

MAU_BIEN_BAN_HOP_GHI_AM = """# BẢN CHÉP ÂM THANH CUỘC HỌP GIAO BAN (MINH HỌA BUỔI 2 – MEETING AI)
(Dữ liệu giả lập mô phỏng đầu ra nhận diện giọng nói từ 1 cuộc họp 15 phút)

[00:05] Giám đốc: Hôm nay mình rà nhanh 3 việc: tình hình thang máy sảnh B, kế hoạch chào thuê tầng 7 mới trống và lịch diễn tập PCCC quý IV.
[00:42] Anh Hùng (Kỹ thuật): Thang máy số 2 hôm qua báo lỗi cảm biến cửa, bên bảo trì đã chỉnh tạm nhưng đề nghị thay cảm biến mới để tránh kẹt giờ cao điểm. Chi phí dự kiến khoảng 14 triệu, thứ Năm này lắp được nếu duyệt hôm nay.
[01:30] Giám đốc: Đồng ý ưu tiên an toàn, Hùng gửi ngay đề xuất kèm 2 báo giá so sánh trước 16h chiều nay để tôi ký.
[02:15] Chị Lan (Kinh doanh): Tầng 7 còn 220 m² trống từ đầu tháng. Có 2 khách đã đi xem, khách thứ nhất muốn chia nhỏ 100 m², khách thứ hai hỏi thuê nguyên sàn nhưng đề nghị miễn 30 ngày thi công.
[03:10] Giám đốc: Lan lập bảng so sánh dòng tiền giữa 2 phương án đó gửi sáng thứ Tư để mình chốt. Còn lịch diễn tập PCCC thì sao?
[04:00] Anh Hùng (Kỹ thuật): Cảnh sát PCCC khu vực hẹn dự kiến sáng thứ Bảy ngày 21/11, cần gửi thông báo trước cho toàn bộ khách thuê ít nhất 7 ngày.
[04:45] Giám đốc: Vậy bộ phận Hành chính soạn thông báo PCCC gửi khách trước thứ Sáu tuần này nhé. Chốt xong 3 việc đó, tuần sau họp lại kiểm tra tiến độ.
"""


# ================================================================ Buổi 3 – Nghiên cứu, Phân tích dữ liệu & Mô phỏng

MAU_DU_LIEU_VAN_HANH = [
    ["Thang", "Khu_vuc", "Dien_tich_m2", "Dien_tich_thue_m2", "Ty_le_lap_day_%", "Doanh_thu_tr", "Chi_phi_van_hanh_tr", "Cong_no_qua_han_tr"],
    ["2026-06", "Khu A (Hạng B+)", 2000, 1860, 93.0, 740, 270, 18],
    ["2026-06", "Khu B (Hạng B)",  1800, 1440, 80.0, 510, 225, 32],
    ["2026-06", "Khu C (Hạng C)",  1500, 1050, 70.0, 315, 205, 54],
    ["2026-07", "Khu A (Hạng B+)", 2000, 1880, 94.0, 755, 272, 15],
    ["2026-07", "Khu B (Hạng B)",  1800, 1476, 82.0, 528, 228, 35],
    ["2026-07", "Khu C (Hạng C)",  1500, 1080, 72.0, 324, 208, 60],
    ["2026-08", "Khu A (Hạng B+)", 2000, 1900, 95.0, 770, 275, 20],
    ["2026-08", "Khu B (Hạng B)",  1800, 1494, 83.0, 536, 230, 38],
    ["2026-08", "Khu C (Hạng C)",  1500, 1065, 71.0, 320, 210, 66],
    ["2026-09", "Khu A (Hạng B+)", 2000, 1900, 95.0, 775, 278, 16],
    ["2026-09", "Khu B (Hạng B)",  1800, 1512, 84.0, 545, 234, 40],
    ["2026-09", "Khu C (Hạng C)",  1500, 1110, 74.0, 334, 212, 71],
    ["2026-10", "Khu A (Hạng B+)", 2000, 1920, 96.0, 785, 280, 14],
    ["2026-10", "Khu B (Hạng B)",  1800, 1530, 85.0, 470, 236, 42],  # điểm bất thường cố ý để minh họa AI phát hiện
    ["2026-10", "Khu C (Hạng C)",  1500, 1110, 74.0, 336, 214, 78],
    ["2026-11", "Khu A (Hạng B+)", 2000, 1920, 96.0, 795, 282, 15],
    ["2026-11", "Khu B (Hạng B)",  1800, 1548, 86.0, 560, 238, 36],
    ["2026-11", "Khu C (Hạng C)",  1500, 1125, 75.0, 342, 216, 82],
]

MAU_KHAO_SAT_KHACH_THUE = [
    ["Ma_PH", "Diem_hai_long_5", "Nhan_xet_tu_do"],
    ["PH01", 3, "Buổi chiều khu hành lang phía Tây hơi nóng, điều hòa làm mát chậm sau 14h."],
    ["PH02", 5, "Lễ tân hỗ trợ tiếp khách và nhận bưu phẩm rất nhanh, thái độ thân thiện."],
    ["PH03", 2, "Giờ tan tầm 17h30 chờ thang máy khá lâu, có hôm mất gần 5 phút mới xuống được hầm."],
    ["PH04", 4, "Vệ sinh khu vực chung sạch sẽ, tuy nhiên hầm gửi xe máy buổi sáng hơi chật."],
    ["PH05", 3, "Điều hòa phòng họp nhỏ hay chảy nước nhẹ, đã báo kỹ thuật xử lý 1 lần nhưng vẫn lặp lại."],
    ["PH06", 2, "Bãi đỗ xe ô tô khách đến họp thiếu chỗ vào sáng thứ Hai và thứ Tư."],
    ["PH07", 5, "Đội kỹ thuật xử lý sự cố bóng đèn rất nhanh, gọi 15 phút là có mặt."],
    ["PH08", 3, "Thang máy số 2 đôi lúc đóng cửa hơi gấp, nên kiểm tra lại cảm biến."],
    ["PH09", 4, "Không gian sảnh đẹp, chuyên nghiệp; mong tòa nhà mở rộng thêm ổ cắm khu chờ."],
    ["PH10", 2, "Hầm B2 sóng điện thoại yếu và hơi bí khí vào giờ cao điểm."],
    ["PH11", 3, "Nhiệt độ điều hòa trung tâm không đồng đều giữa khu gần cửa kính và khu trong."],
    ["PH12", 4, "Hóa đơn phí dịch vụ gửi đúng hạn, rõ ràng, dễ đối chiếu cho kế toán."],
    ["PH13", 2, "Chờ thang máy buổi sáng từ 8h15 đến 8h45 bị ùn ở sảnh tầng 1."],
    ["PH14", 3, "Mong tăng thêm nhân sự điều phối bãi xe máy khung giờ 8h–9h."],
    ["PH15", 5, "Bảo vệ hỗ trợ dẫn xe chu đáo, an ninh ra vào thẻ từ rất yên tâm."],
]


# ================================================================ Buổi 4 – Kho tri thức RAG & Bảo mật

MAU_SO_TAY_VAN_HANH = """# SỔ TAY QUY ĐỊNH VẬN HÀNH TÒA NHÀ (TÀI LIỆU MẪU MINH HỌA RAG – BUỔI 4)
Mã tài liệu: ST-VH-2026 | Hiệu lực: 01/01/2026 (Dữ liệu giả lập)

## 1. Giờ hoạt động & Dịch vụ ngoài giờ
- Giờ làm việc tiêu chuẩn: Thứ Hai–Thứ Sáu (08h00–18h00), Thứ Bảy (08h00–12h00).
- Khách thuê cần sử dụng điều hòa ngoài giờ phải đăng ký qua biểu mẫu nội bộ trước 16h00 cùng ngày.

## 2. Thẩm quyền duyệt ưu đãi giá thuê
- Nhân viên kinh doanh: chào theo đúng bảng giá niêm yết, không tự ý giảm giá.
- Trưởng phòng kinh doanh: được duyệt giảm tối đa 3% so với giá niêm yết cho hợp đồng từ 24 tháng trở lên.
- Mức giảm trên 3% hoặc miễn tiền thuê trên 15 ngày: bắt buộc trình Giám đốc phê duyệt bằng văn bản.

## 3. Quy định thi công nội thất (Fit-out)
- Khách thuê phải nộp bản vẽ sơ bộ và đăng ký với Ban quản lý trước tối thiểu 48 giờ làm việc.
- Mọi hạng mục khoan cắt gây ồn hoặc phát sinh mùi sơn chỉ được thi công từ 18h00–22h00 các ngày thường hoặc thứ Bảy, Chủ nhật.

## 4. Thời gian phản hồi sự cố kỹ thuật
- Sự cố khẩn cấp (mất điện, kẹt thang máy, rò rỉ nước lớn): kỹ thuật có mặt tại hiện trường trong tối đa 15 phút.
- Sự cố thông thường (thay bóng đèn, chỉnh khóa cửa, vệ sinh bổ sung): xử lý trong vòng 04 giờ làm việc.

## 5. Quy trình nhắc thanh toán
- Quá hạn 05 ngày: kế toán gửi email nhắc lịch lần 1.
- Quá hạn 15 ngày: lập báo cáo trình Ban Giám đốc trước khi gửi công văn chính thức.
"""

MAU_TAI_LIEU_CAN_AN_DANH = """# MẪU HỒ SƠ CHỨA THÔNG TIN NHẠY CẢM (MINH HỌA BUỔI 4 – ẨN DANH HÓA DỮ LIỆU CẤP 3)
(Toàn bộ tên, số giấy tờ và tài khoản dưới đây đều là dữ liệu giả lập)

BÊN THUÊ: Công ty TNHH Thương mại Minh Tâm (MST: 0109998887)
Người đại diện: Ông Nguyễn Văn A – Chức vụ: Giám đốc
Số CCCD: 001085012345 – Cấp ngày: 12/05/2021 – SĐT cá nhân: 0901.234.567
Email cá nhân: nguyenvana.director@example.vn
Số tài khoản doanh nghiệp: 1903.8888.9999 tại Ngân hàng Mẫu – Chi nhánh Hà Nội

[GHI CHÚ NỘI BỘ – KHÔNG CHIA SẺ RA NGOÀI]
- Giá niêm yết đang chào: 360.000 đ/m²/tháng.
- Giá sàn mật Giám đốc duyệt tối thiểu để chốt bằng được khách này: 315.000 đ/m²/tháng.

ĐIỀU KHOẢN CẦN RÀ SOÁT RỦI RO PHÁP LÝ:
- Bên thuê đề nghị chỉ đặt cọc 01 tháng tiền thuê, được chấm dứt hợp đồng bất kỳ lúc nào với báo trước 15 ngày và không chịu phạt nếu doanh thu công ty giảm.
"""


# ================================================================ Buổi 5 – AI Agent & Tự động hóa

MAU_EMAIL_PHAN_LOAI = """# BỘ 5 EMAIL MẪU (MINH HỌA BUỔI 5 – AI PHÂN LOẠI & ĐIỀU PHỐI TỰ ĐỘNG)
(Dữ liệu giả lập)

--- EMAIL 1 ---
Người gửi: Văn phòng Tầng 6 (Phòng 602)
Tiêu đề: Điều hòa bị nhỏ nước xuống bàn làm việc
Nội dung: Từ 9h sáng nay miệng gió điều hòa trên bàn kế toán bị nhỏ nước liên tục, đề nghị kỹ thuật lên kiểm tra gấp giúp chúng tôi.

--- EMAIL 2 ---
Người gửi: Kế toán Công ty đối tác X
Tiêu đề: Đề nghị gia hạn lịch thanh toán quý IV thêm 7 ngày
Nội dung: Do thủ tục phê duyệt chuyển khoản từ công ty mẹ bị chậm, chúng tôi xin phép thanh toán tiền thuê kỳ này vào ngày 12 thay vì ngày 05.

--- EMAIL 3 ---
Người gửi: Khách hàng tiềm năng Y
Tiêu đề: Hỏi thuê mặt bằng 180–200 m² nhận bàn giao đầu tháng sau
Nội dung: Công ty chúng tôi cần tìm văn phòng cho 25 nhân sự, ưu tiên có sẵn phòng họp, nhờ gửi báo giá và hẹn lịch xem mặt bằng chiều thứ Năm.

--- EMAIL 4 ---
Người gửi: Lễ tân Tầng 9
Tiêu đề: Đăng ký làm ngoài giờ thứ Bảy tuần này
Nội dung: Công ty có 6 nhân sự làm việc từ 09h00 đến 16h00 thứ Bảy để kiểm kê cuối tháng, xin đăng ký bật điều hòa khu vực phòng 904.

--- EMAIL 5 ---
Người gửi: Đại diện Công ty Z
Tiêu đề: Thắc mắc về chỉ số điện tháng 10 trên hóa đơn
Nội dung: Tiền điện tháng này tăng 35% so với tháng trước trong khi số nhân sự không đổi, nhờ Ban quản lý gửi ảnh chụp công tơ để đối chiếu.
"""


# ================================================================ Buổi 6 – Vibe Coding & Chiến lược AI

MAU_PROMPT_TAO_CONG_CU = """# MẪU ĐẶC TẢ VIBE CODING (MINH HỌA BUỔI 6 – TẠO CÔNG CỤ TỪ NGÔN NGỮ TỰ NHIÊN)

Vai trò: Bạn là kỹ sư phát triển ứng dụng web nội bộ.
Mục tiêu: Tạo một ứng dụng web 1 trang (HTML/CSS/JS) gọn gàng, chạy được ngay trên trình duyệt máy tính và điện thoại, dùng làm "Công cụ tính nhanh Báo giá thuê văn phòng".

Các ô nhập liệu:
1. Diện tích thuê (m²)
2. Đơn giá thuê niêm yết (đ/m²/tháng)
3. Phí dịch vụ (đ/m²/tháng)
4. Mức ưu đãi giảm giá (%)
5. Số tháng đặt cọc (mặc định 3 tháng)
6. Số ngày miễn tiền thuê thi công (Fit-out)

Kết quả tự động tính và hiển thị ngay:
- Tổng chi phí hàng tháng (tiền thuê sau ưu đãi + phí dịch vụ + VAT 10%)
- Tổng tiền đặt cọc ban đầu
- Giá thuê thực tế bình quân sau khi quy đổi ưu đãi miễn tiền thuê trên kỳ hạn 24 tháng
- Nút "Sao chép bản tóm tắt báo giá" để dán thẳng vào Zalo/Email gửi khách.

Yêu cầu kỹ thuật & kiểm soát:
- Toàn bộ phép tính chạy bằng JavaScript thuần (0 đồng chi phí AI API khi vận hành).
- Hiển thị định dạng tiền Việt Nam dễ đọc, có kiểm tra đầu vào hợp lệ (không nhận số âm).
"""


MAU_MO_TA_TOA_NHA = """# MÔ TẢ TÒA NHÀ ĐỂ AI DỰNG SLIDE / BROCHURE (MINH HỌA BUỔI 2 – PRESENTATION AI)
(Dữ liệu giả lập – dùng thử với Gamma, Copilot PowerPoint, Gemini Slides hoặc ChatGPT/Claude)

Tên tòa nhà: Tòa văn phòng Mẫu (hạng B) – 12 tầng nổi, 2 tầng hầm.
Vị trí: mặt đường lớn, cách trung tâm hành chính quận 5 phút đi xe; gần 2 tuyến xe buýt.
Diện tích sàn điển hình: 650 m²/tầng; đang trống: tầng 7 (220 m²) và tầng 9 (380 m²), chia nhỏ được từ 100 m².
Giá chào thuê: 340.000 đ/m²/tháng (chưa VAT); phí dịch vụ 65.000 đ/m²/tháng.
Tiện ích: 4 thang máy tốc độ cao, điều hòa trung tâm, máy phát dự phòng 100% tải, bãi xe 2 tầng hầm, lễ tân & an ninh 24/7, phòng họp chung đặt theo giờ.
Điểm khác biệt: hỗ trợ miễn tiền thuê thi công tối đa 15 ngày; hợp đồng linh hoạt từ 24 tháng; đội kỹ thuật có mặt trong 15 phút khi có sự cố khẩn.
Khách hàng mục tiêu: công ty công nghệ, văn phòng đại diện 20–60 nhân sự.

Yêu cầu gợi ý cho AI: dựng bộ 6 slide giới thiệu (Bìa · Vị trí · Mặt bằng trống · Tiện ích · Chính sách thuê · Liên hệ),
giọng văn chuyên nghiệp, mỗi slide tối đa 40 chữ; KHÔNG tự thêm con số, giải thưởng hay chứng chỉ không có trong mô tả;
ảnh minh họa phải ghi chú "Hình ảnh minh họa tạo bằng AI".
"""


def _phieu_cong_to_png():
    """Ảnh chụp giả lập phiếu ghi chỉ số công tơ viết tay (Buổi 2 – Vision).

    Cố ý có 1 số bị gạch sửa (phòng 604) và 1 số viết mờ, khó đọc (phòng 605) để AI phải gắn cờ
    'cần đối chiếu ảnh gốc'. Dựng bằng Pillow + font Windows; seed cố định để ảnh luôn giống nhau.
    """
    import random
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    rnd = random.Random(2026)
    fonts = Path("C:/Windows/Fonts")

    def font(name, size):
        try:
            return ImageFont.truetype(str(fonts / name), size)
        except OSError:
            return ImageFont.load_default()

    W, H = 1400, 1000
    img = Image.new("RGB", (W, H), (247, 244, 236))
    d = ImageDraw.Draw(img)
    for _ in range(9000):  # vân giấy nhẹ
        x, y = rnd.randrange(W), rnd.randrange(H)
        g = rnd.randint(228, 242)
        d.point((x, y), fill=(g, g - 3, g - 10))
    f_title, f_head, f_cell = font("arialbd.ttf", 34), font("arialbd.ttf", 22), font("arial.ttf", 20)
    f_hand, f_hand_s = font("segoepr.ttf", 30), font("segoepr.ttf", 24)
    f_note = font("Candarai.ttf", 27)  # font viết tay của Windows thiếu dấu tiếng Việt → ghi chú dùng Candara nghiêng
    ink, ink_light = (28, 52, 140), (120, 135, 190)

    d.text((70, 50), "PHIẾU GHI CHỈ SỐ CÔNG TƠ ĐIỆN – NƯỚC", font=f_title, fill=(25, 25, 25))
    d.text((70, 100), "Tầng: 6        Kỳ ghi: tháng 11/2026        Mẫu BM-KT-07 (dữ liệu giả lập)", font=f_cell, fill=(60, 60, 60))

    cols = [70, 200, 420, 640, 840, 1040, 1330]
    heads = ["Phòng", "Điện – số cũ", "Điện – số mới", "Nước – số cũ", "Nước – số mới", "Ghi chú"]
    top, rh = 160, 95
    for i, h in enumerate(heads):
        d.text((cols[i] + 12, top + 30), h, font=f_head, fill=(30, 30, 30))
    rows = [
        ("601", "12.480", "13.105", "342", "356", ""),
        ("602", "8.915", "9.390", "210", "219", "khách báo điện tăng"),
        ("603", "15.230", "15.230", "128", "128", "phòng trống"),
        ("604", "10.044", "10.621", "288", "301", ""),
        ("605", "6.702", "7.018", "175", "183", ""),
    ]
    n = len(rows) + 1
    for r in range(n + 1):
        y = top + r * rh
        d.line([(cols[0], y), (cols[-1], y)], fill=(70, 70, 70), width=2)
    for x in cols:
        d.line([(x, top), (x, top + n * rh)], fill=(70, 70, 70), width=2)

    for r, row in enumerate(rows, 1):
        y = top + r * rh + 22
        for c, val in enumerate(row):
            if not val:
                continue
            fnt = f_note if c == 5 else f_hand
            x = cols[c] + 14 + rnd.randint(-4, 6)
            yy = y + rnd.randint(-5, 5)
            if row[0] == "604" and c == 2:
                # số viết sai bị gạch, số đúng viết chen phía trên
                d.text((x, yy + 14), "10.612", font=f_hand_s, fill=ink)
                d.line([(x - 4, yy + 32), (x + 100, yy + 26)], fill=ink, width=3)
                d.text((x + 70, yy - 16), val, font=f_hand_s, fill=ink)
                continue
            if row[0] == "605" and c == 2:
                layer = Image.new("RGBA", (220, 70), (0, 0, 0, 0))
                ImageDraw.Draw(layer).text((6, 8), val, font=f_hand, fill=ink_light + (255,))
                layer = layer.filter(ImageFilter.GaussianBlur(2.3))
                img.paste(layer, (x, yy), layer)
                continue
            d.text((x, yy), val, font=fnt, fill=ink)

    d.text((70, top + n * rh + 40), "Người ghi:", font=f_cell, fill=(60, 60, 60))
    d.text((190, top + n * rh + 28), "Hùng – KT", font=f_hand, fill=ink)
    d.text((760, top + n * rh + 40), "Ngày ghi:", font=f_cell, fill=(60, 60, 60))
    d.text((870, top + n * rh + 28), "30/11/2026", font=f_hand, fill=ink)

    img = img.rotate(-1.4, resample=Image.BICUBIC, expand=False, fillcolor=(200, 198, 190))
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def _csv_text(rows):
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerows(rows)
    return buf.getvalue()


FILES = {
    "mau_ghi_chu_thong_bao.txt": (
        MAU_GHI_CHU_THONG_BAO,
        "Buổi 1 · Ghi chú nhanh để minh họa AI chuyển đổi giọng văn & ngữ cảnh",
    ),
    "mau_bao_gia_sua_chua.txt": (
        MAU_BAO_GIA_SUA_CHUA,
        "Buổi 2 · Mẫu báo giá có 1 lỗi phép nhân & điều kiện loại trừ để minh họa AI bóc tách + Excel kiểm số",
    ),
    "mau_hop_dong_ban_goc.md": (
        MAU_HOP_DONG_BAN_GOC,
        "Buổi 2 · Mẫu 5 điều khoản hợp đồng gốc (dùng đối chiếu với bản đối tác sửa)",
    ),
    "mau_hop_dong_ban_sua.md": (
        MAU_HOP_DONG_BAN_SUA,
        "Buổi 2 · Bản đối tác chỉnh sửa rải rác để minh họa AI đối chiếu & soi rủi ro",
    ),
    "mau_bien_ban_hop_ghi_am.txt": (
        MAU_BIEN_BAN_HOP_GHI_AM,
        "Buổi 2 · Bản chép âm thanh cuộc họp 15 phút để minh họa Meeting AI rút trích đầu việc",
    ),
    "mau_phieu_chi_so_cong_to.png": (
        _phieu_cong_to_png(),
        "Buổi 2 · Ảnh chụp phiếu ghi chỉ số công tơ viết tay (có 1 số bị gạch sửa & 1 số viết mờ) để minh họa Vision đọc ảnh ra bảng",
    ),
    "mau_mo_ta_toa_nha.txt": (
        MAU_MO_TA_TOA_NHA,
        "Buổi 2 · Mô tả tòa nhà để minh họa AI dựng nhanh bộ slide / brochure giới thiệu",
    ),
    "mau_du_lieu_van_hanh_6thang.csv": (
        _csv_text(MAU_DU_LIEU_VAN_HANH),
        "Buổi 3 · Bảng dữ liệu 6 tháng (có 1 điểm bất thường) để minh họa Code Interpreter / Python",
    ),
    "mau_khao_sat_khach_thue.csv": (
        _csv_text(MAU_KHAO_SAT_KHACH_THUE),
        "Buổi 3 · 15 nhận xét tự do để minh họa AI phân tích dữ liệu định tính kết hợp định lượng",
    ),
    "mau_so_tay_van_hanh.md": (
        MAU_SO_TAY_VAN_HANH,
        "Buổi 4 · Sổ tay vận hành ngắn để nạp thử NotebookLM / RAG có trích nguồn",
    ),
    "mau_tai_lieu_can_an_danh.txt": (
        MAU_TAI_LIEU_CAN_AN_DANH,
        "Buổi 4 · Mẫu hồ sơ chứa CCCD & giá sàn mật để minh họa quy trình ẩn danh dữ liệu Cấp 3",
    ),
    "mau_email_phan_loai.txt": (
        MAU_EMAIL_PHAN_LOAI,
        "Buổi 5 · 5 email mẫu đa chủ đề để minh họa AI phân loại & điều phối tự động",
    ),
    "mau_prompt_tao_cong_cu.txt": (
        MAU_PROMPT_TAO_CONG_CU,
        "Buổi 6 · Bản đặc tả mẫu dùng Vibe Coding tạo công cụ tính báo giá web trong vài phút",
    ),
}


def write_files():
    TARGET.mkdir(parents=True, exist_ok=True)
    # Xóa file cũ không còn nằm trong danh mục để thư mục luôn gọn sạch
    for old in TARGET.iterdir():
        if old.is_file() and old.name not in FILES:
            old.unlink()
    for name, (content, _) in FILES.items():
        if isinstance(content, bytes):
            (TARGET / name).write_bytes(content)
        else:
            (TARGET / name).write_text(content, encoding="utf-8")
    return list(FILES.keys())
