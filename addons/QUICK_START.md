# Tóm Tắt Nhanh - Hệ Thống Quản Lý Chấm Công và Tính Lương

## 🎯 Mục Đích
Quản lý chấm công hàng ngày và tính lương cuối tháng của một tổ chức.

## 📦 Các Module Được Tạo

| Module | Tên Hiển Thị | Chức Năng | Phụ Thuộc |
|--------|------------|----------|---------|
| **nhan_su** | Quản Lý Nhân Sự | Quản lý thông tin nhân viên | base |
| **cham_cong** | Chấm Công | Quản lý chấm công hàng ngày | base, nhan_su |
| **tinh_luong** | Tính Lương | Tính toán lương | base, nhan_su, cham_cong |
| **dashboard_hr** | Dashboard Quản Lý Nhân Sự | Tổng quan thống kê | base, nhan_su, cham_cong, tinh_luong |

## 🔑 Các Model Chính

### 1. nhan_su.nhan_vien (Nhân Viên)
```python
- ma_dinh_danh (Mã định danh - unique)
- ho_ten (Họ tên)
- ngay_sinh (Ngày sinh)
- email, so_dien_thoai (Liên hệ)
- chuc_vu, phong_ban (Công việc)
- luong_co_ban (Lương cơ bản)
- trang_thai (Đang làm/Nghỉ việc/Tạm nghỉ)
- One2many: cham_cong_ids, tinh_luong_ids
```

### 2. ca_lam_viec (Ca Làm Việc)
```python
- name (Tên ca)
- gio_bat_dau (Giờ bắt đầu)
- gio_ket_thuc (Giờ kết thúc)
- tong_gio (Tổng giờ - auto calculate)
```

### 3. cham_cong.record (Bản Chấm Công)
```python
- nhan_vien_id (FK → nhan_su.nhan_vien)
- ngay_cham_cong (Ngày chấm công)
- ca_id (FK → ca_lam_viec)
- gio_bat_dau, gio_ket_thuc (Giờ làm)
- tong_gio_lam (auto calculate)
- trang_thai (Có mặt/Vắng/Đi trễ/Về sớm/Nghỉ phép)
- Ràng buộc: unique(nhan_vien_id, ngay_cham_cong)
```

### 4. tinh_luong.record (Bảng Tính Lương)
```python
- nhan_vien_id (FK → nhan_su.nhan_vien)
- thang_nam (MM/YYYY format - unique)
- tong_gio (từ chấm công - auto)
- tong_ngay (từ chấm công - auto)
- luong_co_ban (readonly)
- luong_theo_gio (auto: (luong_co_ban/160)*tong_gio)
- tong_thuong (auto sum từ khoản thưởng)
- tong_tru (auto sum từ khoản trừ)
- luong_thuc_nhan (auto: luong_theo_gio + thuong - tru)
- trang_thai (Nộp tạo/Đã duyệt/Đã thanh toán)
- One2many: cac_khoan_tru_ids
- Methods: action_duyet(), action_thanh_toan()
```

### 5. tinh_luong.cac_khoan_tru (Khoản Trừ/Thưởng)
```python
- tinh_luong_id (FK → tinh_luong.record)
- ten_khoan (Tên khoản)
- loai (Trừ/Thưởng)
- so_tien (Số tiền)
- ghi_chu (Ghi chú)
```

## 🔄 Luồng Công Việc

### Ngày Hàng Ngày:
1. Tạo bản chấm công cho mỗi nhân viên
2. Chọn ca làm việc hoặc nhập giờ thủ công
3. Lưu trạng thái (Có mặt/Vắng mặt/v.v.)

### Cuối Tháng:
1. Tạo bảng tính lương (MM/YYYY)
2. Hệ thống tự động:
   - Tính tổng giờ từ chấm công
   - Tính lương theo giờ
   - Tính thưởng/trừ
   - Tính lương thực nhận
3. Thêm/sửa các khoản trừ/thưởng nếu cần
4. Duyệt bảng lương
5. Thanh toán
6. In/Xuất bảng lương

## 📊 Dashboard Tổng Quan
```
┌─ Thống Kê Nhân Viên ──────────┐
│ [Tổng NV: 45] [Đang Làm: 43]  │
└───────────────────────────────┘

┌─ Chấm Công Hôm Nay ───────────┐
│ [Có Mặt: 40] [Vắng: 2]        │
└───────────────────────────────┘

┌─ Tính Lương Tháng ────────────┐
│ [Nộp Tạo: 15] [Đã Duyệt: 20]  │
│ [Đã Thanh Toán: 25]            │
└───────────────────────────────┘
```

## 📐 Công Thức Tính Lương
```
Lương Thực Nhận = Lương Theo Giờ + Thưởng - Trừ

Lương Theo Giờ = (Lương Cơ Bản / 160) × Tổng Giờ Làm
                 (160 giờ = 20 ngày × 8 giờ/ngày)

Ví dụ:
- Lương cơ bản: 10.000.000 VNĐ/tháng
- Tổng giờ làm: 140 giờ
- Thưởng: 500.000 VNĐ
- Trừ: 800.000 VNĐ

Lương Theo Giờ = (10.000.000 / 160) × 140 = 8.750.000 VNĐ
Lương Thực Nhận = 8.750.000 + 500.000 - 800.000 = 8.450.000 VNĐ
```

## 🔐 Quyền Truy Cập

| Nhóm | Quyền Thao Tác |
|-----|----------------|
| **Người dùng** | Xem, Tạo, Sửa (không xóa) |
| **Quản lý** | Toàn quyền |

## 📋 Danh Sách Menu

```
Human Resources
├── Dashboard
│   └── [Dashboard Quản Lý Nhân Sự]
├── Nhân Sự
│   └── Nhân Viên
├── Chấm Công
│   ├── Chấm Công
│   └── Ca Làm Việc
└── Tính Lương
    └── Bảng Tính Lương
```

## 💾 Cách Cài Đặt

1. Copy 4 module vào thư mục `odoo/addons/`
2. Truy cập **Apps > Update Apps List**
3. Cài đặt theo thứ tự:
   - nhan_su
   - cham_cong
   - tinh_luong
   - dashboard_hr

## 📁 Cấu Trúc Thư Mục

Mỗi module bao gồm:
```
module_name/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── *.py (model definitions)
├── views/
│   ├── *.xml (views)
│   └── menu.xml
├── controllers/
│   └── __init__.py
└── security/
    └── ir.model.access.csv
```

Module tinh_luong còn có:
```
tinh_luong/
└── reports/
    ├── bang_luong_template.xml
    └── bang_luong_report.xml
```

## 🎨 Báo Cáo

### In Bảng Lương
- Định dạng HTML và PDF
- Tên file: `Bảng Lương - MM/YYYY`
- Chứa đầy đủ thông tin lương chi tiết

## ✨ Tính Năng Chính

✅ **Quản lý nhân viên** - Hồ sơ chi tiết  
✅ **Chấm công hàng ngày** - Ghi nhận có mặt/vắng mặt  
✅ **Quản lý ca làm việc** - Linh hoạt theo yêu cầu  
✅ **Tính lương tự động** - Dựa trên chấm công  
✅ **Quản lý thưởng/trừ** - Linh hoạt theo chính sách  
✅ **Duyệt bảng lương** - Quy trình làm việc rõ ràng  
✅ **Xuất báo cáo** - In HTML/PDF  
✅ **Dashboard tổng quan** - Theo dõi tình hình  
✅ **Quyền truy cập** - Kiểm soát chi tiết  
✅ **Ràng buộc dữ liệu** - Đảm bảo tính toàn vẹn  

## 🚀 Bắt Đầu Nhanh

1. **Tạo nhân viên** → Menu > Nhân Sự > Nhân Viên
2. **Tạo ca làm việc** → Menu > Chấm Công > Ca Làm Việc
3. **Chấm công** → Menu > Chấm Công > Chấm Công (mỗi ngày)
4. **Tính lương** → Menu > Tính Lương > Bảng Tính Lương (cuối tháng)
5. **Duyệt & In** → Duyệt → Thanh toán → In Bảng Lương

---

**Hệ thống sẵn sàng sử dụng!** 🎉
