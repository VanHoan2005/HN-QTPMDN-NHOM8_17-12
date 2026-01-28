# Cấu Trúc Thư Mục Hệ Thống Quản Lý Chấm Công và Tính Lương

```
odoo/addons/
│
├── nhan_su/                          # Module Quản Lý Nhân Sự
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── nhan_vien.py              # Model nhân viên
│   ├── views/
│   │   ├── nhan_vien.xml             # View quản lý nhân viên
│   │   └── menu.xml                  # Menu
│   ├── controllers/
│   │   └── __init__.py
│   └── security/
│       └── ir.model.access.csv       # Quyền truy cập
│
├── cham_cong/                        # Module Quản Lý Chấm Công
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── ca_lam_viec.py            # Model ca làm việc
│   │   └── cham_cong_record.py       # Model bản chấm công
│   ├── views/
│   │   ├── ca_lam_viec_views.xml    # View ca làm việc
│   │   ├── cham_cong_record_views.xml # View chấm công
│   │   └── menu.xml                  # Menu
│   ├── controllers/
│   │   └── __init__.py
│   └── security/
│       └── ir.model.access.csv
│
├── tinh_luong/                       # Module Tính Lương
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── tinh_luong_record.py      # Model bảng tính lương
│   │   └── cac_khoan_tru.py          # Model khoản trừ/thưởng
│   ├── views/
│   │   ├── tinh_luong_record_views.xml # View bảng tính lương
│   │   ├── cac_khoan_tru_views.xml    # View khoản trừ/thưởng
│   │   └── menu.xml                  # Menu
│   ├── controllers/
│   │   └── __init__.py
│   ├── security/
│   │   └── ir.model.access.csv
│   └── reports/
│       ├── bang_luong_template.xml   # Template báo cáo bảng lương
│       └── bang_luong_report.xml     # Định nghĩa báo cáo
│
├── dashboard_hr/                     # Module Dashboard
│   ├── __init__.py
│   ├── __manifest__.py
│   ├── views/
│   │   ├── dashboard_views.xml       # View dashboard
│   │   └── menu.xml                  # Menu
│   └── controllers/
│       └── __init__.py
│
└── README_HR_SYSTEM.md               # Tài liệu hướng dẫn
```

## Chi Tiết Các File Quan Trọng

### 1. Model Nhân Viên (nhan_su/models/nhan_vien.py)
- Class: `NhanVien`
- Model name: `nhan_su.nhan_vien`
- Các trường chính:
  - Mã định danh (unique)
  - Họ tên
  - Thông tin cá nhân
  - Thông tin công việc
  - Thông tin hợp đồng

### 2. Model Ca Làm Việc (cham_cong/models/ca_lam_viec.py)
- Class: `CaLamViec`
- Model name: `ca_lam_viec`
- Các trường:
  - Tên ca
  - Giờ bắt đầu
  - Giờ kết thúc
  - Tổng giờ (computed)

### 3. Model Chấm Công (cham_cong/models/cham_cong_record.py)
- Class: `ChamCongRecord`
- Model name: `cham_cong.record`
- Các trường:
  - Nhân viên (Many2one)
  - Ca làm việc (Many2one)
  - Ngày chấm công
  - Giờ làm
  - Trạng thái
  - Ràng buộc: unique(nhan_vien_id, ngay_cham_cong)

### 4. Model Bảng Tính Lương (tinh_luong/models/tinh_luong_record.py)
- Class: `TinhLuongRecord`
- Model name: `tinh_luong.record`
- Các trường:
  - Nhân viên (Many2one)
  - Tháng/năm
  - Tổng giờ (auto từ chấm công)
  - Lương theo giờ (auto)
  - Thưởng (auto từ khoản trừ)
  - Trừ (auto từ khoản trừ)
  - Lương thực nhận (auto)
  - Trạng thái
  - Ràng buộc: unique(nhan_vien_id, thang_nam)
  - Hành động: action_duyet(), action_thanh_toan()

### 5. Model Khoản Trừ/Thưởng (tinh_luong/models/cac_khoan_tru.py)
- Class: `CacKhoanTru`
- Model name: `tinh_luong.cac_khoan_tru`
- Các trường:
  - Bảng tính lương (Many2one)
  - Tên khoản
  - Loại (trừ/thưởng)
  - Số tiền
  - Ghi chú

## Mối Quan Hệ Giữa Các Model

```
nhan_su.nhan_vien (1)
    ↓
    ├─→ (Many) cham_cong.record
    │   ├─→ (1) ca_lam_viec
    │
    └─→ (Many) tinh_luong.record
        └─→ (Many) tinh_luong.cac_khoan_tru
```

## Các View Chính

1. **Tree View** - Hiển thị danh sách dưới dạng bảng
2. **Form View** - Hiển thị chi tiết một bản ghi
3. **Search View** - Hỗ trợ tìm kiếm và lọc
4. **Board View** (Dashboard) - Hiển thị thống kê tổng quát

## Menu Cấu Trúc

```
Human Resources
├── Dashboard (dashboard_hr)
├── Nhân Sự (nhan_su)
│   └── Nhân Viên
├── Chấm Công (cham_cong)
│   ├── Chấm Công
│   └── Ca Làm Việc
└── Tính Lương (tinh_luong)
    └── Bảng Tính Lương
```

## Phụ Thuộc Giữa Các Module

```
dashboard_hr
    ↓
    ├── base
    ├── nhan_su
    ├── cham_cong
    └── tinh_luong
        ↓
        ├── base
        ├── nhan_su
        └── cham_cong
            ↓
            ├── base
            └── nhan_su
                ↓
                └── base
```

## Thứ Tự Cài Đặt

1. **nhan_su** (phụ thuộc vào base)
2. **cham_cong** (phụ thuộc vào base, nhan_su)
3. **tinh_luong** (phụ thuộc vào base, nhan_su, cham_cong)
4. **dashboard_hr** (phụ thuộc vào base, nhan_su, cham_cong, tinh_luong, board)
