# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime


class ChamCongRecord(models.Model):
    _name = 'cham.cong.record'
    _description = 'Bảng chấm công'
    _order = 'ngay_cham_cong DESC'

    nhan_vien_id = fields.Many2one(
        'hr.employee',
        string="Nhân viên",
        required=True,
        ondelete='cascade'
    )
    ca_id = fields.Many2one(
        'cham_cong.ca_lam_viec',
        string="Ca làm việc",
        required=True
    )
    ngay_cham_cong = fields.Date(
        "Ngày chấm công",
        required=True,
        default=fields.Date.today
    )
    gio_bat_dau = fields.Float("Giờ bắt đầu")
    gio_ket_thuc = fields.Float("Giờ kết thúc")
    tong_gio_lam = fields.Float("Tổng giờ làm", compute='_compute_tong_gio_lam', store=True)
    trang_thai = fields.Selection([
        ('co_mat', 'Có mặt'),
        ('vang_mat', 'Vắng mặt'),
        ('di_tre', 'Đi trễ'),
        ('ve_som', 'Về sớm'),
        ('nghi_phep', 'Nghỉ phép'),
    ], string="Trạng thái", default='co_mat')
    ghi_chu = fields.Text("Ghi chú")

    @api.depends('gio_bat_dau', 'gio_ket_thuc')
    def _compute_tong_gio_lam(self):
        for record in self:
            if record.gio_bat_dau and record.gio_ket_thuc:
                if record.gio_ket_thuc >= record.gio_bat_dau:
                    record.tong_gio_lam = record.gio_ket_thuc - record.gio_bat_dau
                else:
                    record.tong_gio_lam = (24 - record.gio_bat_dau) + record.gio_ket_thuc
            else:
                record.tong_gio_lam = 0

    _sql_constraints = [
        ('unique_nhan_vien_date',
         'unique(nhan_vien_id, ngay_cham_cong)',
         'Một nhân viên chỉ có thể chấm công một lần mỗi ngày!'),
    ]