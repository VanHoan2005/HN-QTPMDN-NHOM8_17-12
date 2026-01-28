# -*- coding: utf-8 -*-
from odoo import models, fields, api


class NhanVien(models.Model):
    _name = 'nhan_su.nhan_vien'
    _description = 'Thông tin nhân viên'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'ho_ten'

    # Thông tin cơ bản
    ma_dinh_danh = fields.Char("Mã định danh", required=True, copy=False, tracking=True)
    ho_ten = fields.Char("Họ tên", required=True, tracking=True)
    ngay_sinh = fields.Date("Ngày sinh", tracking=True)
    gioi_tinh = fields.Selection([
        ('nam', 'Nam'), 
        ('nu', 'Nữ'), 
        ('khac', 'Khác')
    ], "Giới tính", tracking=True)
    
    # Thông tin liên hệ
    email = fields.Char("Email", tracking=True)
    so_dien_thoai = fields.Char("Số điện thoại", tracking=True)
    dia_chi = fields.Text("Địa chỉ")
    que_quan = fields.Char("Quê quán")
    
    # Thông tin công việc
    chuc_vu = fields.Char("Chức vụ", tracking=True)
    phong_ban = fields.Char("Phòng ban", tracking=True)
    luong_co_ban = fields.Float("Lương cơ bản", tracking=True)
    ngay_vao_lam = fields.Date("Ngày vào làm", tracking=True)
    ngay_ket_thuc = fields.Date("Ngày kết thúc")
    trang_thai = fields.Selection([
        ('dang_lam', 'Đang làm'),
        ('nghi_viec', 'Nghỉ việc'),
        ('tam_nghi', 'Tạm nghỉ'),
    ], "Trạng thái", default='dang_lam', tracking=True)
    
    # Thông tin hợp đồng
    loai_hop_dong = fields.Selection([
        ('thu_viec', 'Thử việc'),
        ('chinh_thuc', 'Chính thức'),
        ('theo_hop_dong', 'Theo hợp đồng'),
    ], "Loại hợp đồng", tracking=True)
    so_hop_dong = fields.Char("Số hợp đồng")
    
    # Computed fields
    tuoi = fields.Integer("Tuổi", compute='_compute_tuoi', store=True)
    
    _sql_constraints = [
        ('ma_dinh_danh_unique', 'unique(ma_dinh_danh)', 'Mã định danh đã tồn tại!'),
    ]
    
    @api.depends('ngay_sinh')
    def _compute_tuoi(self):
        from datetime import date
        for record in self:
            if record.ngay_sinh:
                today = date.today()
                record.tuoi = today.year - record.ngay_sinh.year - (
                    (today.month, today.day) < (record.ngay_sinh.month, record.ngay_sinh.day)
                )
            else:
                record.tuoi = 0
    
    # Relationships (inverse from One2many in child models)
    # cham_cong_ids - automatically created from cham_cong.record.nhan_vien_id
    # tinh_luong_ids - automatically created from tinh_luong.record.nhan_vien_id