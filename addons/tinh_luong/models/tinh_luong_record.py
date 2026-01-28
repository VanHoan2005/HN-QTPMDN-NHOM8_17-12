# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime
from dateutil.relativedelta import relativedelta


class TinhLuongRecord(models.Model):
    _name = 'tinh.luong.record'
    _description = 'Bảng tính lương'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'thang_nam DESC'
    _rec_name = 'display_name'

    nhan_vien_id = fields.Many2one(
        'nhan_su.nhan_vien',
        string="Nhân viên",
        required=True,
        ondelete='cascade',
        tracking=True
    )
    thang_nam = fields.Char(
        "Tháng/Năm",
        required=True,
        help="Format: MM/YYYY",
        tracking=True
    )
    
    # Display name
    display_name = fields.Char(
        "Tên hiển thị",
        compute='_compute_display_name',
        store=True
    )
    
    # Dữ liệu chấm công
    tong_gio = fields.Float("Tổng giờ làm", readonly=True, tracking=True)
    tong_ngay = fields.Float("Tổng ngày làm", readonly=True, tracking=True)
    
    # Lương cơ bản
    luong_co_ban = fields.Float("Lương cơ bản", readonly=True, tracking=True)
    luong_theo_gio = fields.Float("Lương theo giờ", compute='_compute_luong_theo_gio', store=True)
    
    # Các khoản thưởng
    tong_thuong = fields.Float(
        "Tổng thưởng",
        compute='_compute_tong_thuong',
        store=True
    )
    
    # Các khoản trừ
    tong_tru = fields.Float(
        "Tổng trừ",
        compute='_compute_tong_tru',
        store=True
    )
    
    # Lương thực nhận
    luong_thuc_nhan = fields.Float(
        "Lương thực nhận",
        compute='_compute_luong_thuc_nhan',
        store=True,
        tracking=True
    )
    
    # Relationship
    cac_khoan_tru_ids = fields.One2many(
        'tinh.luong.cac_khoan_tru',
        'tinh_luong_id',
        string="Các khoản trừ/thưởng"
    )
    
    trang_thai = fields.Selection([
        ('no_tao', 'Nộp tạo'),
        ('da_duyet', 'Đã duyệt'),
        ('da_thanh_toan', 'Đã thanh toán'),
    ], string="Trạng thái", default='no_tao', tracking=True)
    
    ghi_chu = fields.Text("Ghi chú")

    @api.depends('nhan_vien_id', 'thang_nam')
    def _compute_display_name(self):
        for record in self:
            if record.nhan_vien_id and record.thang_nam:
                record.display_name = f"{record.nhan_vien_id.ho_ten} - {record.thang_nam}"
            else:
                record.display_name = "Bảng lương mới"

    @api.onchange('nhan_vien_id', 'thang_nam')
    def _onchange_nhan_vien_thang_nam(self):
        """Tự động lấy dữ liệu lương và chấm công"""
        if self.nhan_vien_id and self.thang_nam:
            # Validate format
            if '/' not in self.thang_nam:
                return
            
            parts = self.thang_nam.split('/')
            if len(parts) != 2:
                return
            
            try:
                thang, nam = parts
                thang = int(thang)
                nam = int(nam)
            except ValueError:
                return
            
            # Lấy lương cơ bản
            self.luong_co_ban = self.nhan_vien_id.luong_co_ban
            
            # Tính tổng giờ từ chấm công
            start_date = datetime(nam, thang, 1)
            end_date = start_date + relativedelta(months=1)
            
            cham_cong = self.env['cham.cong.record'].search([
                ('nhan_vien_id', '=', self.nhan_vien_id.id),
                ('ngay_cham_cong', '>=', start_date.strftime('%Y-%m-%d')),
                ('ngay_cham_cong', '<', end_date.strftime('%Y-%m-%d')),
                ('trang_thai', '=', 'co_mat'),
            ])
            
            self.tong_gio = sum(cham_cong.mapped('tong_gio_lam'))
            self.tong_ngay = len(cham_cong)

    @api.depends('luong_co_ban', 'tong_gio')
    def _compute_luong_theo_gio(self):
        for record in self:
            if record.tong_gio > 0 and record.luong_co_ban > 0:
                # Giả sử 1 tháng = 160 giờ làm việc (20 ngày * 8 giờ)
                record.luong_theo_gio = (record.luong_co_ban / 160) * record.tong_gio
            else:
                record.luong_theo_gio = 0

    @api.depends('cac_khoan_tru_ids', 'cac_khoan_tru_ids.loai', 'cac_khoan_tru_ids.so_tien')
    def _compute_tong_thuong(self):
        for record in self:
            record.tong_thuong = sum(
                record.cac_khoan_tru_ids.filtered(
                    lambda x: x.loai == 'thuong'
                ).mapped('so_tien')
            )

    @api.depends('cac_khoan_tru_ids', 'cac_khoan_tru_ids.loai', 'cac_khoan_tru_ids.so_tien')
    def _compute_tong_tru(self):
        for record in self:
            record.tong_tru = sum(
                record.cac_khoan_tru_ids.filtered(
                    lambda x: x.loai == 'tru'
                ).mapped('so_tien')
            )

    @api.depends('luong_theo_gio', 'tong_thuong', 'tong_tru')
    def _compute_luong_thuc_nhan(self):
        for record in self:
            record.luong_thuc_nhan = record.luong_theo_gio + record.tong_thuong - record.tong_tru

    def action_duyet(self):
        """Duyệt bảng lương"""
        self.write({'trang_thai': 'da_duyet'})
        self.message_post(body="Bảng lương đã được duyệt")

    def action_thanh_toan(self):
        """Thanh toán lương"""
        self.write({'trang_thai': 'da_thanh_toan'})
        self.message_post(body="Đã thanh toán lương")

    _sql_constraints = [
        ('unique_nhan_vien_thang',
         'unique(nhan_vien_id, thang_nam)',
         'Bảng lương của nhân viên này trong tháng đã tồn tại!'),
    ]