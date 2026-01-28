# Hệ Thống Quản Lý Chấm Công và Tính Lương

## Giới Thiệu

Hệ thống được xây dựng để quản lý chấm công hàng ngày và tính lương cuối tháng của một tổ chức. Gồm 4 module chính: **dashboard_hr**, **nhan_su**, **cham_cong** và **tinh_luong**.

## Cấu Trúc Module

### 1. **dashboard_hr** - Dashboard Quản Lý Nhân Sự
Module cung cấp dashboard tổng quan với các thống kê:
- Tổng số nhân viên đang làm việc
- Chấm công hôm nay (Có mặt, Vắng mặt, Đi trễ, Về sớm)
- Thống kê tính lương (Nộp tạo, Đã duyệt, Đã thanh toán)

**Phụ thuộc:** base, nhan_su, cham_cong, tinh_luong, board

### 2. **nhan_su** - Quản Lý Nhân Sự
Module quản lý thông tin nhân viên với các chức năng:
- Quản lý hồ sơ nhân viên
- Quản lý thông tin cơ bản (họ tên, ngày sinh, email, điện thoại)
- Quản lý thông tin công việc (chức vụ, phòng ban, lương cơ bản)
- Quản lý hợp đồng lao động
- Xem lịch sử chấm công và tính lương

**Model chính:**
- `nhan_su.nhan_vien` - Thông tin nhân viên

**Trường dữ liệu:**
- Mã định danh (unique)
- Họ tên
- Ngày sinh, giới tính
- Email, số điện thoại
- Địa chỉ, quê quán
- Chức vụ, phòng ban
- Lương cơ bản
- Ngày vào làm, ngày kết thúc
- Trạng thái (Đang làm/Nghỉ việc/Tạm nghỉ)
- Loại hợp đồng
- Số hợp đồng

**Phụ thuộc:** base

---

### 3. **cham_cong** - Quản Lý Chấm Công
Module quản lý chấm công hàng ngày với các chức năng:
- Ghi nhận check-in/check-out
- Quản lý ca làm việc
- Theo dõi thống kê chấm công

**Models chính:**
- `ca_lam_viec` - Ca làm việc
- `cham_cong.record` - Bản chấm công

**Ca Làm Việc:**
- Tên ca
- Giờ bắt đầu
- Giờ kết thúc
- Tổng giờ (auto-calculate)

**Bản Chấm Công:**
- Nhân viên (Many2one -> nhan_su.nhan_vien)
- Ngày chấm công
- Ca làm việc
- Giờ bắt đầu, giờ kết thúc
- Tổng giờ làm (auto-calculate)
- Trạng thái (Có mặt/Vắng mặt/Đi trễ/Về sớm/Nghỉ phép)
- Ghi chú

**Ràng buộc:** Một nhân viên chỉ có thể chấm công 1 lần mỗi ngày

**Phụ thuộc:** base, nhan_su

---

### 4. **tinh_luong** - Quản Lý Tính Lương
Module tính toán và quản lý lương với các chức năng:
- Tính lương tự động dựa trên chấm công
- Quản lý các khoản trừ và thưởng
- Duyệt bảng lương
- Xuất bảng lương (HTML/PDF)

**Models chính:**
- `tinh_luong.record` - Bảng tính lương
- `tinh_luong.cac_khoan_tru` - Các khoản trừ/thưởng

**Bảng Tính Lương:**
- Nhân viên (Many2one -> nhan_su.nhan_vien)
- Tháng/Năm (Format: MM/YYYY, unique)
- Tổng giờ làm (auto-calculated từ chấm công)
- Tổng ngày làm (auto-calculated)
- Lương cơ bản (readonly, lấy từ nhân viên)
- Lương theo giờ (auto-calculated: (lương_cơ_bản/160) * tổng_giờ)
- Tổng thưởng (auto-calculated)
- Tổng trừ (auto-calculated)
- Lương thực nhận (auto-calculated: lương_theo_giờ + thưởng - trừ)
- Trạng thái (Nộp tạo/Đã duyệt/Đã thanh toán)
- Ghi chú

**Các Khoản Trừ/Thưởng:**
- Tên khoản
- Loại (Trừ/Thưởng)
- Số tiền
- Ghi chú

**Hành động:**
- `action_duyet()` - Chuyển trạng thái từ "Nộp tạo" -> "Đã duyệt"
- `action_thanh_toan()` - Chuyển trạng thái từ "Đã duyệt" -> "Đã thanh toán"

**Báo cáo:**
- In bảng lương (HTML)
- In bảng lương (PDF)

**Phụ thuộc:** base, nhan_su, cham_cong

---

## Luồng Công Việc

### 1. Quản Lý Nhân Viên
```
Tạo hồ sơ nhân viên 
  → Nhập thông tin cơ bản
  → Nhập thông tin công việc
  → Nhập thông tin hợp đồng
  → Lưu
```

### 2. Chấm Công Hàng Ngày
```
Mỗi ngày:
  → Tạo bản chấm công
  → Chọn nhân viên
  → Chọn ca làm việc
  → Nhập giờ bắt đầu/kết thúc (hoặc auto từ ca)
  → Chọn trạng thái
  → Lưu
```

### 3. Tính Lương Cuối Tháng
```
Cuối tháng:
  → Tạo bảng tính lương
  → Chọn nhân viên
  → Nhập tháng/năm (MM/YYYY)
  → Hệ thống auto-calculate:
       - Tổng giờ làm từ chấm công
       - Lương theo giờ
       - Các khoản trừ/thưởng
       - Lương thực nhận
  → Thêm các khoản trừ/thưởng nếu cần
  → Duyệt bảng lương (action_duyet)
  → Thanh toán (action_thanh_toan)
  → In/Xuất bảng lương
```

---

## Cài Đặt

### 1. Copy các module vào thư mục addons:
```
odoo/addons/
  ├── nhan_su/
  ├── cham_cong/
  ├── tinh_luong/
  └── dashboard_hr/
```

### 2. Cập nhật danh sách module:
- Truy cập **Apps** trong Odoo
- Click **Update Apps List**
- Tìm kiếm các module: "Quản Lý Nhân Sự", "Chấm Công", "Tính Lương", "Dashboard Quản Lý Nhân Sự"
- Click **Install** trên mỗi module

### 3. Thứ tự cài đặt:
1. nhan_su (Quản Lý Nhân Sự)
2. cham_cong (Chấm Công)
3. tinh_luong (Tính Lương)
4. dashboard_hr (Dashboard Quản Lý Nhân Sự)

---

## Sử Dụng

### Truy cập các menu:
- **Human Resources > Dashboard** - Dashboard tổng quan
- **Human Resources > Nhân Sự > Nhân Viên** - Quản lý nhân viên
- **Human Resources > Chấm Công > Chấm Công** - Quản lý chấm công
- **Human Resources > Chấm Công > Ca Làm Việc** - Quản lý ca làm việc
- **Human Resources > Tính Lương > Bảng Tính Lương** - Quản lý bảng lương

---

## Quyền Truy Cập

### Người dùng (base.group_user):
- Xem chấm công
- Tạo/sửa chấm công (nhưng không xóa)
- Xem lương
- Tạo/sửa lương (nhưng không xóa)
- Xem thông tin nhân viên

### Người quản lý (base.group_erp_manager):
- Toàn quyền trên tất cả các model

---

## Tính Toán Lương

### Công Thức Cơ Bản:
```
Lương Thực Nhận = Lương Theo Giờ + Thưởng - Trừ

Trong đó:
  Lương Theo Giờ = (Lương Cơ Bản / 160) × Tổng Giờ Làm
  
  Giả sử: 1 tháng = 160 giờ làm việc (20 ngày × 8 giờ/ngày)
```

### Ví Dụ:
```
- Nhân viên: Nguyễn Văn A
- Lương cơ bản: 10,000,000 VNĐ/tháng
- Tổng giờ làm trong tháng: 140 giờ
- Khoản thưởng: 500,000 VNĐ
- Khoản trừ (BHXH, thuế, v.v.): 800,000 VNĐ

Tính toán:
  Lương Theo Giờ = (10,000,000 / 160) × 140 = 8,750,000 VNĐ
  Lương Thực Nhận = 8,750,000 + 500,000 - 800,000 = 8,450,000 VNĐ
```

---

## Báo Cáo và Xuất Dữ Liệu

### In Bảng Lương:
1. Truy cập **Bảng Tính Lương**
2. Chọn bản lương cần in
3. Click nút **In Bảng Lương** hoặc **In Bảng Lương (PDF)**
4. File sẽ được tạo với tên: `Bảng Lương - MM/YYYY`

---

## Lưu Ý

- Chỉ có thể chấm công 1 lần mỗi ngày cho mỗi nhân viên
- Bảng lương chỉ tính từ các bản chấm công có trạng thái "Có mặt"
- Tháng/năm trong bảng lương phải theo format: MM/YYYY (ví dụ: 01/2024)
- Sau khi duyệt bảng lương, có thể thanh toán
- Có thể in/xuất báo cáo bảng lương ở bất kỳ trạng thái nào

---

## Hỗ Trợ và Phát Triển Tiếp Theo

Các chức năng có thể mở rộng trong tương lai:
- Tích hợp bảng kê lương với ngân hàng
- Tự động tính BHXH, thuế thu nhập cá nhân
- Báo cáo chi tiết lương theo phòng ban
- Lịch sử lương chi tiết
- Xuất file Excel
- Thông báo lương cho nhân viên qua email

---

**Phiên bản:** 1.0.0  
**Tác giả:** Your Company  
**Website:** http://www.yourcompany.com
