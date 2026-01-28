# 🔧 Hướng Dẫn Khắc Phục Lỗi Odoo

## ❌ Lỗi Gặp Phải

```
KeyError: 'nhan_vien'
KeyError: 'nhan_vien_id'
```

## ✅ Các Bước Khắc Phục

### 1. **Xóa Database**
```bash
# Từ Odoo Web UI:
# Settings > Database > Delete Database
# Hoặc từ terminal:
dropdb odoo-fitdnu
```

### 2. **Xóa Cache Python**
```bash
# Xóa tất cả __pycache__ folders
find /path/to/addons -type d -name __pycache__ -exec rm -rf {} +
```

### 3. **Khởi Động Odoo Mới**
```bash
# Từ thư mục Odoo:
./odoo-bin -d odoo-fitdnu --addons-path=addons
```

### 4. **Tạo Database Mới**
- Truy cập: http://localhost:8069
- Nhập tên database: `odoo-fitdnu`
- Đặt mật khẩu admin
- Chọn **Load Demonstration data**
- Click **Create Database**

### 5. **Cài Đặt Modules**
Đợi trang load xong, sau đó:

1. Truy cập **Apps**
2. Click **Update Apps List** (hoặc Clear Filters)
3. Tìm kiếm: **nhan_su**
4. Cài đặt: **Quản Lý Nhân Sự**
5. Tìm kiếm: **cham_cong**
6. Cài đặt: **Chấm Công**
7. Tìm kiếm: **tinh_luong**
8. Cài đặt: **Tính Lương**
9. Tìm kiếm: **dashboard_hr**
10. Cài đặt: **Dashboard Quản Lý Nhân Sự**

### 6. **Kiểm Tra Cài Đặt**
Sau khi cài đặt xong:
- Truy cập **Human Resources** menu
- Bạn sẽ thấy các submenu:
  - Dashboard
  - Nhân Sự > Nhân Viên
  - Chấm Công > Chấm Công / Ca Làm Việc
  - Tính Lương > Bảng Tính Lương

---

## 🛠️ Nếu Vẫn Gặp Lỗi

### **Tùy Chọn A: Cài Đặt Lại Từ Scratch**
```bash
# 1. Dừng Odoo
Ctrl + C

# 2. Xóa database
dropdb odoo-fitdnu

# 3. Xóa cache
rm -rf ~/.cache/pip
rm -rf /path/to/odoo/addons/*/__pycache__

# 4. Khởi động lại
./odoo-bin -d odoo-fitdnu --addons-path=addons
```

### **Tùy Chọn B: Xóa Logs Cũ**
```bash
# Xóa file logs
rm -rf ~/.local/share/Odoo
```

### **Tùy Chọn C: Kiểm Tra File XML**
Đảm bảo tất cả file XML đều có:
- `<field name="model">nhan_su.nhan_vien</field>` (KHÔNG phải `nhan_vien`)
- `<field name="res_model">nhan_su.nhan_vien</field>` (KHÔNG phải `nhan_vien`)

---

## 📝 Các Thay Đổi Đã Thực Hiện

### **Sửa Lỗi Model Name**
- ✅ Model name: `nhan_su.nhan_vien` (KHÔNG phải `nhan_vien`)
- ✅ Loại bỏ One2many từ parent model (tự động tạo từ child)
- ✅ Thêm dependencies: `'depends': ['base', 'cham_cong', 'tinh_luong']`

### **File Đã Sửa**
1. `nhan_su/__manifest__.py` - Thêm dependencies
2. `nhan_su/models/nhan_vien.py` - Loại bỏ One2many fields
3. `nhan_su/views/nhan_vien.xml` - Loại bỏ notebook pages

---

## ✨ Sau Khi Sửa Xong

Bạn sẽ có:
- ✅ 4 modules hoạt động đúng
- ✅ Không lỗi model reference
- ✅ Dashboard tổng quan hoạt động
- ✅ Chấm công hàng ngày
- ✅ Tính lương tự động
- ✅ In báo cáo bảng lương

---

## 🆘 Nếu Cần Giúp Đỡ

1. Kiểm tra **Odoo Logs**
   ```bash
   # Tìm dòng lỗi đầu tiên
   tail -100 ~/.local/share/Odoo/logs/odoo.log
   ```

2. Kiểm tra **Module Dependencies**
   - Đảm bảo cài theo thứ tự: nhan_su → cham_cong → tinh_luong → dashboard_hr

3. **Xóa & Cài Lại**
   - Nếu module đã cài nhưng lỗi, hãy xóa và cài lại từ **Apps > Installed**

---

**Lưu ý:** Sau mỗi thay đổi code, hãy xóa cache và khởi động lại Odoo!
