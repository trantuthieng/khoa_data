"""File luyện tập cho khóa AI for Executives – Quản trị cho thuê văn phòng.

Mọi dữ liệu là giả lập cho doanh nghiệp mẫu "Công ty CP Quản lý Văn phòng An Phát (An Phát Office)",
gồm 4 tòa nhà (Tòa A, Tòa B, Tòa C, Tòa D). Số liệu trong các file khớp chính xác với bài giảng,
mô hình tương tác (ExecLab) và đáp án giảng viên (app/answer_keys/ai_exec.py).

File được sinh vào app/static/labs/exec/ khi chạy tools/ai_exec_course.py.
"""
import csv
import io
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "app" / "static" / "labs" / "exec"
URL = "/static/labs/exec/"


# ================================================================ Buổi 2 – Bóc tách báo giá công trình, HSMT & Hợp đồng

BAO_GIA_MINH_QUAN = """CÔNG TY TNHH XÂY DỰNG MINH QUÂN (ĐƠN VỊ GIẢ LẬP)
BẢNG BÁO GIÁ THI CÔNG CẢI TẠO / FIT-OUT VĂN PHÒNG
Dự án: Cải tạo mặt bằng Tầng 5 – Tòa nhà C (An Phát Office) – Diện tích 300 m2
Số báo giá: BG-MQ-2026/114    |    Ngày lập: 10/11/2026    |    Hiệu lực: 15 ngày

STT | Hạng mục công việc                                      | Quy cách / Vật tư              | ĐVT  | KL  | Đơn giá (đ) | Thành tiền (đ)
----|---------------------------------------------------------|--------------------------------|------|-----|-------------|---------------
1   | Tháo dỡ vách ngăn cũ và thu gom mặt bằng tại tầng 5     | Nhân công + bao bì đóng gói    | m2   | 300 |     120.000 |     36.000.000
2   | Lắp đặt vách thạch cao chống ẩm 2 mặt                   | Khung Vĩnh Tường, tấm Gyproc   | m2   | 180 |     480.000 |     86.400.000
3   | Lắp đặt trần thạch cao thả khu văn phòng và hành lang   | Khung nổi Vĩnh Tường 600x600   | m2   | 300 |     260.000 |     78.000.000
4   | Cung cấp và lắp đặt sàn thảm tấm nhập khẩu              | Thảm tấm 50x50 đế PVC, 6mm     | m2   | 260 |     420.000 |    119.200.000
5   | Hệ thống điện chiếu sáng LED âm trần và ổ cắm sàn       | Đèn Philips 18W, dây Cadivi    | gói  |   1 |  95.000.000 |     95.000.000
6   | Cải tạo miệng gió điều hòa và cân chỉnh ống gió         | Miệng gió nhôm sơn tĩnh điện   | cái  |  12 |   3.500.000 |     42.000.000
7   | Di dời đầu phun PCCC và lập hồ sơ nghiệm thu PCCC       | Đầu phun Tyco, kiểm định PCCC  | gói  |   1 |  65.000.000 |     65.000.000
8   | Sơn nước hoàn thiện tường trong                         | Dulux Inspire 1 lớp lót + 2 phủ| m2   | 360 |      95.000 |     34.200.000
-------------------------------------------------------------------------------------------------------------------------------------------
TỔNG CỘNG (CHƯA BAO GỒM VAT):                                                                                                 555.800.000 đ

ĐIỀU KIỆN THƯƠNG MẠI VÀ LOẠI TRỪ:
1. Thuế GTGT: Đơn giá trên CHƯA bao gồm thuế VAT 10%.
2. Tiến độ thi công: 28 ngày kể từ ngày bàn giao mặt bằng và nhận tạm ứng 30%.
3. Bảo hành công trình: 12 tháng kể từ ngày ký biên bản nghiệm thu bàn giao.
4. Bảo lãnh thực hiện hợp đồng: 5% giá trị hợp đồng theo yêu cầu hồ sơ mời thầu.
5. Ngoại lệ chưa bao gồm trong báo giá:
   - Chi phí vận chuyển phế thải xây dựng ra khỏi tòa nhà (tạm tính riêng 15.000.000 đ nếu chủ đầu tư yêu cầu).
   - Phụ phí thi công ngoài giờ hành chính / cuối tuần (cộng thêm 15% chi phí nhân công nếu tòa nhà cấm khoan cắt ban ngày).
"""

BAO_GIA_HUNG_THINH = """CÔNG TY CP NỘI THẤT HƯNG THỊNH (ĐƠN VỊ GIẢ LẬP)
BÁO GIÁ TRỌN GÓI CẢI TẠO TẦNG 5 – TÒA NHÀ C
Số báo giá: HT-2026-88    |    Ngày: 11/11/2026    |    Hiệu lực: 10 ngày

STT | Nội dung công việc                                      | Thông số kỹ thuật              | ĐVT  | KL  | Đơn giá (đ) | Thành tiền (đ)
----|---------------------------------------------------------|--------------------------------|------|-----|-------------|---------------
1   | Phá dỡ hiện trạng và vận chuyển xà bần ra khỏi tòa nhà  | Trọn gói cả xe chở phế thải    | gói  |   1 |  32.000.000 |     32.000.000
2   | Thi công vách ngăn thạch cao 2 mặt                      | Tấm thạch cao tiêu chuẩn       | m2   | 180 |     450.000 |     81.000.000
3   | Lót thảm văn phòng khu làm việc                         | Thảm tấm văn phòng             | m2   | 260 |     390.000 |    101.400.000
4   | Cung cấp và lắp đặt điện chiếu sáng, ổ cắm              | Đèn LED 18W, dây đồng tiêu chuẩn| gói |   1 |  88.000.000 |     88.000.000
5   | Chuyển vị trí miệng gió điều hòa                        | Miệng gió nhôm                 | cái  |  12 |   4.600.000 |     55.200.000
6   | Di dời cơ học đầu phun Sprinkler                        | Tận dụng đầu phun hiện hữu     | gói  |   1 |  30.000.000 |     30.000.000
7   | Sơn bả hoàn thiện tường nội thất                        | Sơn nước nội thất 2 lớp        | m2   | 360 |      90.000 |     32.400.000
-------------------------------------------------------------------------------------------------------------------------------------------
CỘNG TRƯỚC THUẾ:                                                                                                              420.000.000 đ
THUẾ VAT (10%):                                                                                                                42.000.000 đ
TỔNG GIÁ TRỊ BÁO GIÁ (ĐÃ BAO GỒM VAT):                                                                                        462.000.000 đ

GHI CHÚ VÀ ĐIỀU KIỆN ÁP DỤNG:
- Tiến độ thi công: 35 ngày kể từ ngày ký hợp đồng.
- Thời gian bảo hành: 06 tháng kể từ ngày bàn giao.
- Hạng mục số 6 chỉ bao gồm di dời cơ học đầu phun tại hiện trường; KHÔNG bao gồm chi phí thiết kế bản vẽ hoàn công và thủ tục nghiệm thu PCCC với cơ quan chức năng.
- Hạng mục trần thạch cao chưa đưa vào bảng giá vì nhà thầu đề xuất giữ nguyên trần cũ (nếu thay mới báo giá bổ sung).
- Không yêu cầu bảo lãnh thực hiện hợp đồng; thanh toán 50% ngay khi ký hợp đồng.
"""

HO_SO_MOI_THAU = """# HỒ SƠ MỜI THẦU RÚT GỌN – GÓI CẢI TẠO TẦNG 5 TÒA NHÀ C (GIẢ LẬP)
Đơn vị mời thầu: Công ty CP Quản lý Văn phòng An Phát (An Phát Office)
Mã gói thầu: AP-2026-C05 | Diện tích mặt bằng: 300 m²

## 1. Phạm vi công việc bắt buộc (08 hạng mục)
1. Tháo dỡ vách cũ, thu gom và vận chuyển toàn bộ phế thải ra khỏi tòa nhà.
2. Vách thạch cao chống ẩm 2 mặt: bắt buộc ghi rõ hãng khung (Vĩnh Tường hoặc tương đương) và loại tấm.
3. Trần thạch cao thả toàn bộ 300 m² (hiện trạng trần cũ đã ố vàng, bắt buộc thay mới).
4. Sàn thảm tấm 260 m²: bắt buộc ghi rõ loại đế PVC/Bitumen và độ dày tối thiểu 5,5 mm.
5. Hệ thống điện chiếu sáng LED và ổ cắm sàn (ghi rõ thương hiệu thiết bị).
6. Cải tạo và cân chỉnh 12 miệng gió điều hòa.
7. Di dời đầu phun PCCC **và hoàn tất hồ sơ nghiệm thu PCCC** theo quy định tòa nhà.
8. Sơn hoàn thiện 360 m² tường trong.

## 2. Yêu cầu thương mại & điều kiện tiên quyết
- **Tiến độ tối đa:** Không quá **30 ngày** lịch kể từ ngày bàn giao mặt bằng (khách thuê mới dự kiến nhận bàn giao ngày 20/12/2026).
- **Bảo hành tối thiểu:** **12 tháng** toàn bộ hạng mục.
- **Bảo lãnh thực hiện hợp đồng:** **5%** giá trị hợp đồng.
- **Tạm ứng tối đa:** Không vượt quá **30%** giá trị hợp đồng.
- **Quy định tòa nhà:** Mọi công việc khoan cắt gây ồn chỉ được phép thi công ngoài giờ hành chính (18h00–22h00 hoặc thứ Bảy, Chủ nhật).
- **Điều kiện phạt chậm tiến độ:** 0,2% giá trị hợp đồng/ngày chậm, tối đa 8%.
"""

HOP_DONG_V1 = """# HỢP ĐỒNG THUÊ VĂN PHÒNG – BẢN CHUẨN CÔNG TY (V1)
Mã dự thảo: HD-C501-V1 | TÀI LIỆU GIẢ LẬP
Bên cho thuê (Bên A): Công ty CP Quản lý Văn phòng An Phát
Bên thuê (Bên B): Công ty TNHH Công nghệ Sao Việt

## Điều 1. Diện tích và thời hạn thuê
- Phòng C-501, Tầng 5, Tòa nhà C. Diện tích thuê: 150 m².
- Thời hạn thuê: 36 tháng, từ ngày 01/01/2027 đến hết ngày 31/12/2029.
- Thời gian miễn tiền thuê để thi công nội thất (fit-out): **15 ngày** (từ 16/12/2026 đến 31/12/2026); Bên B vẫn thanh toán phí dịch vụ và điện nước phát sinh trong thời gian fit-out.

## Điều 2. Giá thuê, điều chỉnh giá và phí ngoài giờ
- Đơn giá thuê: 350.000 đ/m²/tháng (52.500.000 đ/tháng, chưa VAT).
- Phí dịch vụ quản lý: 70.000 đ/m²/tháng (10.500.000 đ/tháng, chưa VAT).
- **Điều chỉnh giá thuê:** Từ năm thứ 2 trở đi, đơn giá thuê tăng **5%/năm** so với năm liền trước.
- **Phí điều hòa làm việc ngoài giờ:** Sau 18h00 các ngày thứ Hai–thứ Sáu và sau 12h00 thứ Bảy, **Bên B chịu phí 250.000 đ/giờ/khu vực**.

## Điều 3. Tiền đặt cọc và thanh toán
- Tiền đặt cọc đảm bảo thực hiện hợp đồng: tương đương **03 tháng** tiền thuê và phí dịch vụ (189.000.000 đ), thanh toán trong 05 ngày làm việc kể từ ngày ký.
- Thanh toán định kỳ theo quý, trước ngày 05 của tháng đầu quý. Chậm thanh toán chịu lãi phạt 0,05%/ngày trên số tiền chậm trả.

## Điều 4. Chấm dứt trước hạn và hoàn trả mặt bằng
- Nếu Bên B đơn phương chấm dứt hợp đồng trước hạn mà không do lỗi của Bên A, Bên B phải báo trước 60 ngày và mất toàn bộ tiền đặt cọc.
- **Hoàn trả mặt bằng:** Khi hết hạn hoặc chấm dứt hợp đồng, **Bên B có nghĩa vụ tháo dỡ toàn bộ vách ngăn, nội thất đã lắp thêm và hoàn trả mặt bằng về trạng thái tiêu chuẩn ban đầu** (trần, sàn, tường, PCCC nguyên vẹn). Nếu Bên B không thực hiện, Bên A có quyền thuê đơn vị thứ ba thực hiện và khấu trừ chi phí vào tiền đặt cọc.
"""

HOP_DONG_V2 = """# HỢP ĐỒNG THUÊ VĂN PHÒNG – BẢN KHÁCH HÀNG ĐỀ XUẤT SỬA (V2)
Mã dự thảo: HD-C501-V2 | TÀI LIỆU GIẢ LẬP
Bên cho thuê (Bên A): Công ty CP Quản lý Văn phòng An Phát
Bên thuê (Bên B): Công ty TNHH Công nghệ Sao Việt

## Điều 1. Diện tích và thời hạn thuê
- Phòng C-501, Tầng 5, Tòa nhà C. Diện tích thuê: 150 m².
- Thời hạn thuê: 36 tháng, từ ngày 01/01/2027 đến hết ngày 31/12/2029.
- Thời gian miễn tiền thuê để thi công nội thất (fit-out): **45 ngày** kể từ ngày bàn giao mặt bằng; Bên B được miễn cả tiền thuê và phí dịch vụ trong thời gian này.

## Điều 2. Giá thuê, điều chỉnh giá và phí ngoài giờ
- Đơn giá thuê: 350.000 đ/m²/tháng (52.500.000 đ/tháng, chưa VAT).
- Phí dịch vụ quản lý: 70.000 đ/m²/tháng (10.500.000 đ/tháng, chưa VAT).
- **Điều chỉnh giá thuê:** Đơn giá thuê giữ ổn định trong suốt 36 tháng hợp đồng.
- **Phí điều hòa làm việc ngoài giờ:** Bên A hỗ trợ cung cấp điều hòa ngoài giờ miễn phí đến 21h00 hằng ngày cho Bên B (chỉ tính phí từ sau 21h00).

## Điều 3. Tiền đặt cọc và thanh toán
- Tiền đặt cọc đảm bảo thực hiện hợp đồng: tương đương **01 tháng** tiền thuê (52.500.000 đ), thanh toán khi nhận bàn giao mặt bằng.
- Thanh toán định kỳ theo quý, trước ngày 15 của tháng đầu quý.

## Điều 4. Chấm dứt trước hạn và hoàn trả mặt bằng
- Nếu Bên B chấm dứt hợp đồng trước hạn, Bên B chỉ cần báo trước 30 ngày và được hoàn lại tiền đặt cọc sau khi trừ tiền thuê những ngày đã sử dụng.
- **Hoàn trả mặt bằng:** Khi hết hạn hợp đồng, Bên B bàn giao lại mặt bằng theo hiện trạng đang sử dụng tại thời điểm kết thúc hợp đồng.
"""


# ================================================================ Buổi 3 – Dữ liệu 4 tòa nhà 6 tháng (T6–T11/2026)

# Khớp tuyệt đối với Dashboard:
# T11/2026: A=95% (2200->2090m2, 850tr), B=82% (2000->1640m2, 590tr),
#           C=74% (1500->1110m2, 360tr), D=90% (2300->2070m2, 680tr)
# Tổng diện tích = 8.000 m2; Đã thuê T11 = 6.910 m2 (86,4%); Doanh thu T11 = 2.480 tr (2,48 tỷ);
# T10 = 2.292 tr (+8,2% MoM), lấp đầy T10 = 84,3% (+2,1 điểm %);
# Công nợ quá hạn T11 = 185 tr (A=25, B=45, C=85, D=30); HĐ sắp hết hạn 30 ngày = 12 (A=2, B=3, C=5, D=2).

BUILDING_DATA = [
    # Thang, ToaNha, TongDienTich_m2, DienTichThue_m2, TyLeLapDay_pct, DoanhThuThue_Trieu, PhiDichVu_Trieu, TongDoanhThu_Trieu, ChiPhiVanHanh_Trieu, CongNoQuaHan_Trieu, HD_SapHetHan_30Ngay
    ("2026-06", "Tòa nhà A", 2200, 1980, 90.0, 693.0, 87.0, 780.0, 290.0, 15.0, 1),
    ("2026-06", "Tòa nhà B", 2000, 1500, 75.0, 465.0, 55.0, 520.0, 240.0, 30.0, 2),
    ("2026-06", "Tòa nhà C", 1500, 990, 66.0, 267.3, 42.7, 310.0, 215.0, 55.0, 3),
    ("2026-06", "Tòa nhà D", 2300, 1794, 78.0, 520.3, 49.7, 570.0, 255.0, 20.0, 1),

    ("2026-07", "Tòa nhà A", 2200, 2002, 91.0, 700.7, 89.3, 790.0, 292.0, 18.0, 1),
    ("2026-07", "Tòa nhà B", 2000, 1540, 77.0, 477.4, 57.6, 535.0, 242.0, 35.0, 2),
    ("2026-07", "Tòa nhà C", 1500, 1020, 68.0, 275.4, 44.6, 320.0, 218.0, 60.0, 3),
    ("2026-07", "Tòa nhà D", 2300, 1863, 81.0, 540.3, 54.7, 595.0, 260.0, 22.0, 2),

    ("2026-08", "Tòa nhà A", 2200, 2024, 92.0, 718.5, 91.5, 810.0, 295.0, 20.0, 2),
    ("2026-08", "Tòa nhà B", 2000, 1560, 78.0, 483.6, 61.4, 545.0, 245.0, 38.0, 2),
    ("2026-08", "Tòa nhà C", 1500, 1035, 69.0, 279.5, 45.5, 325.0, 220.0, 68.0, 4),
    ("2026-08", "Tòa nhà D", 2300, 1932, 84.0, 560.3, 54.7, 615.0, 265.0, 24.0, 2),

    ("2026-09", "Tòa nhà A", 2200, 2046, 93.0, 726.3, 93.7, 820.0, 298.0, 22.0, 1),
    ("2026-09", "Tòa nhà B", 2000, 1580, 79.0, 489.8, 60.2, 550.0, 248.0, 40.0, 3),
    ("2026-09", "Tòa nhà C", 1500, 1065, 71.0, 287.6, 47.4, 335.0, 224.0, 74.0, 4),
    ("2026-09", "Tòa nhà D", 2300, 1978, 86.0, 573.6, 56.4, 630.0, 268.0, 26.0, 2),

    ("2026-10", "Tòa nhà A", 2200, 2068, 94.0, 734.1, 95.9, 830.0, 300.0, 24.0, 2),
    ("2026-10", "Tòa nhà B", 2000, 1600, 80.0, 496.0, 62.0, 558.0, 250.0, 42.0, 3),
    ("2026-10", "Tòa nhà C", 1500, 1080, 72.0, 297.0, 47.0, 344.0, 226.0, 79.0, 5),
    ("2026-10", "Tòa nhà D", 2300, 1996, 86.8, 504.0, 56.0, 560.0, 270.0, 28.0, 2),

    ("2026-11", "Tòa nhà A", 2200, 2090, 95.0, 752.4, 97.6, 850.0, 302.0, 25.0, 2),
    ("2026-11", "Tòa nhà B", 2000, 1640, 82.0, 524.8, 65.2, 590.0, 255.0, 45.0, 3),
    ("2026-11", "Tòa nhà C", 1500, 1110, 74.0, 310.8, 49.2, 360.0, 230.0, 85.0, 5),
    ("2026-11", "Tòa nhà D", 2300, 2070, 90.0, 621.0, 59.0, 680.0, 275.0, 30.0, 2),
]


def build_building_csv():
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow([
        "Thang", "ToaNha", "TongDienTich_m2", "DienTichThue_m2", "TyLeLapDay_pct",
        "DoanhThuThue_Trieu", "PhiDichVu_Trieu", "TongDoanhThu_Trieu",
        "ChiPhiVanHanh_Trieu", "CongNoQuaHan_Trieu", "HD_SapHetHan_30Ngay",
    ])
    for r in BUILDING_DATA:
        w.writerow(r)
    return "\ufeff" + buf.getvalue()


# ================================================================ Buổi 4 – Kho tri thức nội bộ & Hợp đồng chứa dữ liệu nhạy cảm

SO_TAY_CHINH_SACH = """# SỔ TAY CHÍNH SÁCH CHO THUÊ & VẬN HÀNH – AN PHÁT OFFICE (2026)
Tài liệu nội bộ giả lập | Mã tài liệu: AP-CS-2026-01

## 1. Chính sách đặt cọc và thời gian fit-out
Nguồn: Sổ tay Chính sách An Phát Office (AP-CS-2026-01), Mục 1.
- Mức đặt cọc tiêu chuẩn: **03 tháng** tiền thuê + phí dịch vụ (áp dụng cho mọi hợp đồng từ 12 tháng trở lên).
- Trường hợp khách thuê diện tích trên 500 m² muốn giảm cọc xuống 02 tháng: bắt buộc phải có **phê duyệt bằng văn bản của Giám đốc**. Không áp dụng mức cọc dưới 02 tháng.
- Thời gian miễn tiền thuê thi công nội thất (*fit-out*): tối đa **15 ngày** cho diện tích dưới 200 m² và **30 ngày** cho diện tích từ 200 m² trở lên. Khách thuê vẫn thanh toán phí dịch vụ và điện nước phát sinh trong thời gian fit-out.

## 2. Thẩm quyền giảm giá thuê và ưu đãi thương mại
Nguồn: Sổ tay Chính sách An Phát Office (AP-CS-2026-01), Mục 2.
- Nhân viên kinh doanh: chỉ được chào theo bảng giá niêm yết, **không được tự ý giảm giá**.
- Trưởng phòng kinh doanh: được duyệt giảm tối đa **3%** so với giá niêm yết đối với hợp đồng từ 24 tháng trở lên.
- Giám đốc: phê duyệt mọi mức giảm trên **3%** hoặc ưu đãi miễn tiền thuê vượt khung tiêu chuẩn.

## 3. Chấm dứt hợp đồng trước hạn và hoàn trả mặt bằng
Nguồn: Sổ tay Chính sách An Phát Office (AP-CS-2026-01), Mục 3.
- Khách thuê đơn phương chấm dứt trước hạn phải thông báo bằng văn bản trước tối thiểu **60 ngày** và **mất toàn bộ tiền đặt cọc** (trừ trường hợp hai bên thỏa thuận chuyển nhượng mặt bằng thành công cho khách thuê mới được An Phát chấp thuận).
- Khi kết thúc hợp đồng, khách thuê có trách nhiệm **hoàn trả mặt bằng về hiện trạng tiêu chuẩn ban đầu** (tháo dỡ vách ngăn lắp thêm, phục hồi trần/sàn/hệ thống PCCC).

## 4. Quy trình xử lý sự cố điện, nước và điều hòa (MEP)
Nguồn: Sổ tay Chính sách An Phát Office (AP-CS-2026-01), Mục 4.
- **Mức khẩn cấp** (mất điện toàn tầng, rò rỉ nước lớn, sự cố thang máy/PCCC): Bộ phận Kỹ thuật có mặt trong vòng **15 phút**, xử lý tạm thời trong **02 giờ** và báo cáo trực tiếp Giám đốc nếu ảnh hưởng trên 01 tầng.
- **Mức thông thường** (điều hòa yếu, hỏng đèn cục bộ, tắc thoát nước nhỏ): Bộ phận Kỹ thuật phản hồi trong **01 giờ** và khắc phục trong vòng **24 giờ** làm việc.
- Mọi chi phí thay thế vật tư vượt quá **5.000.000 đ** phải lập phiếu đề xuất trình Giám đốc duyệt trước khi đặt hàng.

## 5. Quy trình nhắc và xử lý công nợ chậm thanh toán
Nguồn: Sổ tay Chính sách An Phát Office (AP-CS-2026-01), Mục 5.
- **Quá hạn 01–07 ngày:** Bộ phận Kế toán gửi email nhắc thanh toán lần 1 kèm sao kê công nợ.
- **Quá hạn 08–15 ngày:** Kế toán phối hợp Bộ phận Kinh doanh gọi điện xác nhận lịch thanh toán và gửi công văn nhắc lần 2 (bắt đầu tính lãi chậm trả 0,05%/ngày).
- **Quá hạn trên 15 ngày:** Báo cáo trực tiếp Giám đốc để xem xét áp dụng biện pháp tạm ngừng dịch vụ ngoài giờ, khấu trừ tiền đặt cọc hoặc gửi thông báo chấm dứt hợp đồng theo điều khoản đã ký.
"""

HOP_DONG_NHAY_CAM = """HỢP ĐỒNG THUÊ VĂN PHÒNG & PHỤ LỤC DỰ TOÁN NỘI BỘ (DỮ LIỆU GIẢ LẬP ĐỂ THỰC HÀNH ẨN DANH)
Số hợp đồng: 2026/HD-AP/089

BÊN CHO THUÊ: Công ty CP Quản lý Văn phòng An Phát
Tài khoản nhận thanh toán: 19038889990012 – Ngân hàng Techcombank CN Hà Nội
Ghi chú nội bộ (KHÔNG GỬI KHÁCH): Giá sàn duyệt tối thiểu của Giám đốc cho phòng A-802 là 310.000 đ/m2; dự toán chi phí hoàn trả cũ còn tồn 42.000.000 đ.

BÊN THUÊ: Công ty TNHH Thương mại Ánh Dương
Mã số thuế: 0109876543
Người đại diện pháp luật: Ông Nguyễn Văn Minh
Số CCCD: 001085012345 (Cấp ngày 12/05/2022 tại Cục CS QLHC về TTXH)
Số điện thoại cá nhân: 0912.345.678 | Email cá nhân: minh.nv.private@gmail.com
Địa chỉ thường trú: Số 48 ngõ 120 Hoàng Quốc Việt, Cầu Giấy, Hà Nội

NỘI DUNG THỎA THUẬN CẦN RÀ SOÁT RỦI RO:
1. Phòng A-802, diện tích 140 m2, giá thuê 340.000 đ/m2/tháng, thời hạn 24 tháng.
2. Tiền đặt cọc: 01 tháng tiền thuê (47.600.000 đ).
3. Bên thuê có quyền cho bên thứ ba thuê lại một phần diện tích mà chỉ cần thông báo qua email trước 07 ngày.
4. Nếu có tranh chấp, hai bên ưu tiên thương lượng; không quy định thời hạn chấm dứt khi Bên thuê chậm thanh toán quá 30 ngày.
"""


# ================================================================ Buổi 5 – Dữ liệu Automation (Công nợ & Email khách thuê)

CONTRACTS_AUTO = [
    ("HD001", "ABC Technology", "A-501", 120, 42.0, "2026-12-20", "Sắp hết hạn", 0.0, 0, "Chưa có phương án gia hạn"),
    ("HD002", "Minh Anh Group", "B-302", 85, 29.75, "2027-06-30", "Đang thuê", 0.0, 0, "Ổn định"),
    ("HD003", "Nova Solutions", "A-801", 150, 52.5, "2027-03-15", "Quá hạn TT", 52.5, 22, "Đã gửi nhắc lần 2"),
    ("HD004", "Global Trading", "C-201", 60, 21.0, "2026-12-30", "Sắp hết hạn", 0.0, 0, "Chưa có phương án gia hạn"),
    ("HD005", "Đông Á Logistics", "C-405", 130, 45.5, "2026-12-25", "Sắp hết hạn", 45.5, 18, "Đang thương thảo gia hạn"),
    ("HD006", "Kỹ thuật Việt Nhật", "B-601", 90, 27.0, "2027-08-15", "Quá hạn TT", 27.0, 16, "Kế toán đang liên hệ"),
    ("HD007", "Sáng Tạo Media", "D-204", 110, 38.5, "2026-12-28", "Sắp hết hạn", 0.0, 0, "Đã chốt gia hạn 24 tháng"),
    ("HD008", "Thịnh Vượng Capital", "D-701", 160, 60.0, "2026-12-22", "Sắp hết hạn", 0.0, 0, "Đang ký phụ lục gia hạn"),
]


def build_contracts_csv():
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow([
        "MaHD", "KhachThue", "Phong", "DienTich_m2", "TienThue_Trieu",
        "NgayHetHan", "TrangThai", "CongNoQuaHan_Trieu", "SoNgayQuaHan", "GhiChu",
    ])
    for r in CONTRACTS_AUTO:
        w.writerow(r)
    return "\ufeff" + buf.getvalue()


EMAIL_KHACH_THUE = """# BỘ 06 EMAIL KHÁCH THUÊ MẪU (DÙNG TEST PHÂN LOẠI TỰ ĐỘNG – BUỔI 5)

--- EMAIL 1 ---
Từ: hanh.nt@abctech.vn (Phòng A-501)
Tiêu đề: Điều hòa phòng họp A-501 bị chảy nước
Nội dung: Chào Ban quản lý, từ 9h sáng nay máy lạnh khu vực phòng họp A-501 bị rỉ nước xuống bàn làm việc. Nhờ kỹ thuật lên kiểm tra gấp giúp chúng tôi trước 11h vì chiều có khách hàng họp.

--- EMAIL 2 ---
Từ: ketoan@novasolutions.vn (Phòng A-801)
Tiêu đề: Xin gia hạn thanh toán tiền thuê tháng 11
Nội dung: Chào bộ phận kế toán, do đối tác chậm chuyển tiền nên công ty xin phép thanh toán khoản 52,5 triệu đồng tiền thuê phòng A-801 vào ngày 15/12. Xin gửi giúp lại hóa đơn VAT bản PDF.

--- EMAIL 3 ---
Từ: ceo@globaltrading.vn (Phòng C-201)
Tiêu đề: Trao đổi gia hạn hợp đồng HD004 và mở rộng thêm 40 m2
Nội dung: Hợp đồng của chúng tôi sắp hết hạn ngày 30/12. Công ty dự kiến gia hạn thêm 2 năm và muốn hỏi phòng C-202 kế bên còn trống không để thuê mở rộng. Đề nghị kinh doanh gửi báo giá ưu đãi.

--- EMAIL 4 ---
Từ: admin@minhanhgroup.vn (Phòng B-302)
Tiêu đề: Đăng ký làm việc ngoài giờ thứ Bảy tuần này
Nội dung: Chúng tôi có 6 nhân viên làm việc ngoài giờ từ 13h00 đến 18h00 thứ Bảy ngày 12/12, cần bật điều hòa khu B-302. Nhờ BQL xác nhận và báo mức phí ngoài giờ.

--- EMAIL 5 ---
Từ: ops@dongalogistics.vn (Phòng C-405)
Tiêu đề: Thang máy số 2 Tòa C có tiếng kêu lạ và rung nhẹ
Nội dung: Sáng nay nhân viên đi thang máy số 2 Tòa C thấy thang dừng tầng 4 bị giật và có tiếng kêu lạ. Đề nghị Ban quản lý kiểm tra an toàn ngay lập tức.

--- EMAIL 6 ---
Từ: legal@thinhvuongcap.vn (Phòng D-701)
Tiêu đề: Gửi lại bản sửa điều khoản đặt cọc phụ lục gia hạn HD008
Nội dung: Chúng tôi đã xem phụ lục gia hạn và đề nghị điều chỉnh mục đặt cọc bổ sung cũng như lịch xuất hóa đơn quý I/2027. Nhờ bộ phận kinh doanh và kế toán phản hồi trong tuần này.
"""


# ================================================================ Buổi 6 – Mã khung Google Apps Script Office Manager

APPS_SCRIPT_STARTER = """// ============================================================================
// OFFICE MANAGER MINI APP – MÃ KHUNG GOOGLE APPS SCRIPT (BUỔI 6)
// Hướng dẫn:
// 1. Tạo 1 Google Sheet tên "AnPhat_Office_Manager", đổi tên sheet 1 thành "HopDong"
// 2. Dòng 1 điền tiêu đề 7 cột:
//    MaHD | KhachThue | Phong | DienTich | TienThue | NgayHetHan | TrangThai
// 3. Vào Tiện ích mở rộng -> Apps Script:
//    - Dán phần Code.gs vào tệp Code.gs
//    - Tạo tệp HTML tên "Index" (Index.html) và dán phần Index.html bên dưới
// 4. Bấm Triển khai -> Tùy chọn triển khai mới -> Ứng dụng web
//    (Chỉ cho phép người trong tổ chức / chính tài khoản của bạn truy cập để bảo mật)
// ============================================================================

// ---------- PHẦN 1: Code.gs ----------
function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('Office Manager – An Phát Office')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.DEFAULT);
}

function getContracts() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('HopDong');
  var rows = sheet.getDataRange().getValues();
  if (rows.length <= 1) return [];
  return rows.slice(1).filter(function(r) { return r[0]; }).map(function(r) {
    return {
      ma: String(r[0]),
      khach: String(r[1]),
      phong: String(r[2]),
      dienTich: Number(r[3]) || 0,
      tienThue: Number(r[4]) || 0,
      hetHan: r[5] instanceof Date
        ? Utilities.formatDate(r[5], 'Asia/Ho_Chi_Minh', 'dd/MM/yyyy')
        : String(r[5]),
      trangThai: String(r[6] || 'Đang thuê')
    };
  });
}

function addContract(item) {
  if (!item || !item.ma || !item.khach) {
    throw new Error('Vui lòng nhập đầy đủ Mã hợp đồng và Tên khách thuê.');
  }
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('HopDong');
  sheet.appendRow([
    String(item.ma).trim(),
    String(item.khach).trim(),
    String(item.phong || '').trim(),
    Number(item.dienTich) || 0,
    Number(item.tienThue) || 0,
    String(item.hetHan || '').trim(),
    String(item.trangThai || 'Đang thuê')
  ]);
  return getContracts();
}

// ---------- PHẦN 2: Index.html ----------
/*
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: system-ui, sans-serif; max-width: 920px; margin: 24px auto; padding: 0 16px; color: #1e293b; }
    .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 16px 0; }
    .card { border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px; background: #f8fafc; }
    .card b { font-size: 24px; display: block; margin-top: 4px; }
    table { width: 100%; border-collapse: collapse; margin-top: 14px; }
    th, td { border-bottom: 1px solid #e2e8f0; padding: 10px 8px; text-align: left; }
    input, select, button { padding: 8px 10px; border-radius: 6px; border: 1px solid #cbd5e1; }
    button { background: #1d4ed8; color: #fff; border: none; cursor: pointer; }
  </style>
</head>
<body>
  <h2>Office Manager – Quản lý hợp đồng cho thuê</h2>
  <div class="cards">
    <div class="card">Tổng hợp đồng<b id="kTotal">0</b></div>
    <div class="card">Sắp hết hạn<b id="kExp">0</b></div>
    <div class="card">Quá hạn TT<b id="kLate">0</b></div>
  </div>
  <div>
    <input id="q" placeholder="Tìm khách thuê hoặc mã HĐ..." oninput="render()">
    <select id="st" onchange="render()">
      <option value="">Tất cả trạng thái</option>
      <option>Đang thuê</option>
      <option>Sắp hết hạn</option>
      <option>Quá hạn TT</option>
    </select>
  </div>
  <table>
    <thead><tr><th>Mã HĐ</th><th>Khách thuê</th><th>Phòng</th><th>DT (m²)</th><th>Thuê (tr)</th><th>Hết hạn</th><th>Trạng thái</th></tr></thead>
    <tbody id="tb"></tbody>
  </table>
  <h3>+ Thêm hợp đồng mới</h3>
  <form onsubmit="submitForm(event)">
    <input id="ma" placeholder="Mã HĐ (HD005)" required>
    <input id="khach" placeholder="Tên khách thuê" required>
    <input id="phong" placeholder="Phòng (C-501)" required>
    <input id="dt" type="number" placeholder="Diện tích m²" required>
    <input id="tien" type="number" step="0.1" placeholder="Tiền thuê (triệu)" required>
    <input id="hh" placeholder="Hết hạn (31/12/2027)" required>
    <select id="tt"><option>Đang thuê</option><option>Sắp hết hạn</option><option>Quá hạn TT</option></select>
    <button type="submit">Lưu vào Google Sheets</button>
  </form>
  <script>
    var DATA = [];
    function render() {
      var q = document.getElementById('q').value.toLowerCase();
      var st = document.getElementById('st').value;
      var list = DATA.filter(function(x) {
        return (!st || x.trangThai === st) && (x.khach.toLowerCase().indexOf(q) >= 0 || x.ma.toLowerCase().indexOf(q) >= 0);
      });
      document.getElementById('kTotal').textContent = DATA.length;
      document.getElementById('kExp').textContent = DATA.filter(function(x) { return x.trangThai === 'Sắp hết hạn'; }).length;
      document.getElementById('kLate').textContent = DATA.filter(function(x) { return x.trangThai === 'Quá hạn TT'; }).length;
      document.getElementById('tb').innerHTML = list.map(function(x) {
        return '<tr><td>' + x.ma + '</td><td>' + x.khach + '</td><td>' + x.phong + '</td><td>' + x.dienTich + '</td><td>' + x.tienThue + '</td><td>' + x.hetHan + '</td><td>' + x.trangThai + '</td></tr>';
      }).join('');
    }
    function submitForm(e) {
      e.preventDefault();
      var item = { ma: ma.value, khach: khach.value, phong: phong.value, dienTich: dt.value, tienThue: tien.value, hetHan: hh.value, trangThai: tt.value };
      google.script.run.withSuccessHandler(function(rows) { DATA = rows; render(); e.target.reset(); }).addContract(item);
    }
    google.script.run.withSuccessHandler(function(rows) { DATA = rows; render(); }).getContracts();
  </script>
</body>
</html>
*/
"""


FILES = {
    "bao_gia_nha_thau_A_minh_quan.txt": (
        BAO_GIA_MINH_QUAN,
        "Báo giá gói cải tạo Tầng 5 – Nhà thầu Minh Quân (cài lỗi nhân dòng #4, chưa VAT, chưa vận chuyển phế thải)",
    ),
    "bao_gia_nha_thau_B_hung_thinh.txt": (
        BAO_GIA_HUNG_THINH,
        "Báo giá gói cải tạo Tầng 5 – Nhà thầu Hưng Thịnh (tổng rẻ hơn nhưng thiếu trần thạch cao, thiếu nghiệm thu PCCC, bảo hành 6 tháng)",
    ),
    "ho_so_moi_thau_fitout_tang5.md": (
        HO_SO_MOI_THAU,
        "Hồ sơ mời thầu rút gọn gói cải tạo Tầng 5 Tòa C (8 hạng mục bắt buộc và điều kiện tiên quyết)",
    ),
    "hop_dong_thue_v1.md": (
        HOP_DONG_V1,
        "Hợp đồng thuê văn phòng phòng C-501 – Bản chuẩn công ty (V1)",
    ),
    "hop_dong_thue_v2.md": (
        HOP_DONG_V2,
        "Hợp đồng thuê văn phòng phòng C-501 – Bản khách hàng đề xuất sửa (V2, cài 5 thay đổi rủi ro)",
    ),
    "du_lieu_cho_thue_an_phat_2026.csv": (
        build_building_csv(),
        "Dữ liệu vận hành 4 tòa nhà (A, B, C, D) 6 tháng T6–T11/2026 — mở trực tiếp bằng Excel hoặc tải lên ChatGPT/Claude",
    ),
    "so_tay_chinh_sach_cho_thue_an_phat.md": (
        SO_TAY_CHINH_SACH,
        "Sổ tay chính sách cho thuê & vận hành An Phát Office (5 mục chuẩn hóa để dựng trợ lý AI nội bộ Buổi 4)",
    ),
    "hop_dong_chua_du_lieu_nhay_cam.txt": (
        HOP_DONG_NHAY_CAM,
        "Hợp đồng mẫu chứa CCCD, số tài khoản, giá sàn nội bộ (giả lập) để thực hành ẩn danh hóa Buổi 4",
    ),
    "danh_sach_hop_dong_cong_no.csv": (
        build_contracts_csv(),
        "Bảng theo dõi 8 hợp đồng, công nợ quá hạn & lịch hết hạn (khớp bản tin tự động 08:00 Buổi 5)",
    ),
    "email_khach_thue_mau.txt": (
        EMAIL_KHACH_THUE,
        "Bộ 06 email khách thuê mẫu (Bảo trì / Thanh toán / Hợp đồng) để kiểm thử phân loại tự động Buổi 5",
    ),
    "khung_google_apps_script_office_manager.txt": (
        APPS_SCRIPT_STARTER,
        "Mã khung Google Apps Script (Code.gs + Index.html) dựng Office Manager Mini App trong Buổi 6",
    ),
}


def write_files():
    TARGET.mkdir(parents=True, exist_ok=True)
    for name, (content, _) in FILES.items():
        (TARGET / name).write_text(content, encoding="utf-8")
    return len(FILES)


if __name__ == "__main__":
    n = write_files()
    print(f"Đã ghi {n} file luyện tập vào {TARGET}")
