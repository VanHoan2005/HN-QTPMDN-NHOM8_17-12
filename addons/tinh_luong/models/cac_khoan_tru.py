# -*- coding: utf-8 -*-
from odoo import models, fields


class CacKhoanTru(models.Model):
    _name = 'tinh.luong.cac_khoan_tru'
    _description = 'Các khoản trừ/thưởng'

    tinh_luong_id = fields.Many2one(
        'tinh.luong.record',
        string="Bảng tính lương",
        required=True,
        ondelete='cascade'
    )
    ten_khoan = fields.Char("Tên khoản", required=True)
    loai = fields.Selection([
        ('tru', 'Trừ'),
        ('thuong', 'Thưởng'),
    ], string="Loại", required=True, default='tru')
    so_tien = fields.Float("Số tiền", required=True, default=0.0)
    ghi_chu = fields.Text("Ghi chú")