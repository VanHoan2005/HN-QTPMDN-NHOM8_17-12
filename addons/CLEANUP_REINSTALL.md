# 🗑️ Hướng Dẫn Xóa Sạch & Cài Đặt Lại

## ⚠️ Vấn Đề
Database cũ chứa cache của model `nhan_vien` (model cũ). Cần xóa sạch và tạo mới.

## 🔥 Các Bước Khắc Phục (Theo Thứ Tự)

### **Bước 1: Dừng Odoo Server**
```bash
# Nhấn Ctrl + C trong terminal chạy Odoo
Ctrl + C
```

### **Bước 2: Xóa Database**
```bash
# Nếu dùng PostgreSQL:
dropdb odoo-fitdnu

# Hoặc từ Odoo Web UI:
# Settings > Database > Delete Database
```

### **Bước 3: Xóa Tất Cả Cache**
```bash
# Xóa Python cache
find ~/odoo/addons -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null

# Xóa Odoo cache
rm -rf ~/.local/share/Odoo/filestore 2>/dev/null

# Xóa session cache
rm -rf ~/.local/share/Odoo/sessions 2>/dev/null
```

### **Bước 4: Xóa File .pyc**
```bash
find ~/odoo/addons -name "*.pyc" -delete 2>/dev/null
```

### **Bước 5: Khởi Động Odoo Mới**
```bash
cd ~/odoo
./odoo-bin -d odoo-fitdnu --addons-path=addons --http-port=8069
```

### **Bước 6: Tạo Database Mới**
1. Mở trình duyệt: http://localhost:8069
2. Nhấp vào **Tạo Database**
3. Điền thông tin:
   - **Tên cơ sở dữ liệu:** `odoo-fitdnu`
   - **Email:** `admin@example.com`
   - **Mật khẩu:** `admin123` (hoặc tùy chọn)
   - **Xác nhận mật khẩu:** `admin123`
   - ✅ Tick: **Tải dữ liệu demo**
4. Click **Tạo cơ sở dữ liệu**
5. Đợi 2-3 phút để Odoo cài đặt modules mặc định

### **Bước 7: Cài Đặt Modules (Theo Thứ Tự)**

Sau khi database được tạo xong:

1. Click **Apps** (hoặc biểu tượng ứng dụng)
2. Nếu thấy modal **Confirm install**, click **Install**
3. Click **Clear Filters** hoặc **Update Apps List**
4. Tìm kiếm: `Quản Lý Nhân Sự` (hoặc tìm `nhan_su`)
   - Click **Install**
   - Đợi xong
5. Tìm kiếm: `Chấm Công` (hoặc tìm `cham_cong`)
   - Click **Install**
   - Đợi xong
6. Tìm kiếm: `Tính Lương` (hoặc tìm `tinh_luong`)
   - Click **Install**
   - Đợi xong
7. Tìm kiếm: `Dashboard Quản Lý Nhân Sự` (hoặc tìm `dashboard_hr`)
   - Click **Install**
   - Đợi xong

### **Bước 8: Kiểm Tra Cài Đặt**
Sau khi tất cả modules được cài xong:

1. Truy cập **Human Resources** (menu chính)
2. Bạn sẽ thấy:
   - ✅ Dashboard
   - ✅ Nhân Sự
   - ✅ Chấm Công
   - ✅ Tính Lương

### **Bước 9: Test Chức Năng**
1. Vào **Human Resources > Nhân Sự > Nhân Viên**
2. Click **Create** để tạo nhân viên mới
3. Nhập thông tin mẫu
4. Click **Save**

---

## 🎯 Nếu Cài Đặt Không Hiển Thị

### **Cách A: Xóa & Cài Lại Module**
1. Vào **Apps > Installed**
2. Tìm module cần xóa
3. Click **Uninstall**
4. Xóa thư mục module: `rm -rf ~/odoo/addons/[module_name]`
5. Cài lại từ file

### **Cách B: Xem Logs**
```bash
# Xem lỗi chi tiết
tail -50 ~/.local/share/Odoo/logs/odoo.log
```

### **Cách C: Xóa Toàn Bộ & Bắt Đầu Lại**
```bash
# Xóa database
dropdb odoo-fitdnu

# Xóa cache
rm -rf ~/.local/share/Odoo/*

# Xóa module cũ
rm -rf ~/odoo/addons/nhan_su
rm -rf ~/odoo/addons/cham_cong
rm -rf ~/odoo/addons/tinh_luong
rm -rf ~/odoo/addons/dashboard_hr

# Copy module mới vào addons
cp -r /path/to/new/modules ~/odoo/addons/

# Khởi động Odoo
cd ~/odoo
./odoo-bin -d odoo-fitdnu --addons-path=addons
```

---

## ✅ Dấu Hiệu Cài Đặt Thành Công

- ✅ Không có lỗi trong logs
- ✅ Menu **Human Resources** hiển thị tất cả submenu
- ✅ Có thể tạo nhân viên
- ✅ Có thể tạo chấm công
- ✅ Có thể tạo bảng tính lương

---

## 📞 Nếu Vẫn Gặp Vấn Đề

1. **Kiểm tra tên model:**
   - Chạy: `grep -r "model>nhan_vien" ~/odoo/addons/nhan_su/`
   - Kết quả phải là: `model>nhan_su.nhan_vien`

2. **Kiểm tra dependencies:**
   - Chạy: `grep "depends" ~/odoo/addons/*/\_\_manifest\_\_.py`
   - Đảm bảo cài theo thứ tự: nhan_su → cham_cong → tinh_luong → dashboard_hr

3. **Kiểm tra file syntax:**
   - XML files phải đúng format
   - Python files phải không có syntax errors

---

**Sau khi hoàn thành các bước trên, hệ thống sẽ hoạt động bình thường!** 🚀
