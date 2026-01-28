# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime, timedelta


class CaLamViec(models.Model):
    _name = 'cham_cong.ca_lam_viec'
    _description = 'Ca làm việc'

    name = fields.Char("Tên ca", required=True)
    gio_bat_dau = fields.Float("Giờ bắt đầu", required=True)
    gio_ket_thuc = fields.Float("Giờ kết thúc", required=True)
    tong_gio = fields.Float("Tổng giờ", compute='_compute_tong_gio', store=True)

    @api.depends('gio_bat_dau', 'gio_ket_thuc')
    def _compute_tong_gio(self):
        for record in self:
            if record.gio_ket_thuc >= record.gio_bat_dau:
                record.tong_gio = record.gio_ket_thuc - record.gio_bat_dau
            else:
                record.tong_gio = (24 - record.gio_bat_dau) + record.gio_ket_thuc