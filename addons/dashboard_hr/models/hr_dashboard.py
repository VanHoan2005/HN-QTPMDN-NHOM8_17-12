# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime, date
from dateutil.relativedelta import relativedelta


class HrDashboard(models.Model):
    _name = 'hr.dashboard'
    _description = 'HR Dashboard'

    name = fields.Char("Dashboard Name", default="HR Dashboard")

    @api.model
    def get_dashboard_data(self):
        """Get all dashboard statistics"""
        return {
            'nhan_vien': self._get_nhan_vien_stats(),
            'cham_cong': self._get_cham_cong_stats(),
            'tinh_luong': self._get_tinh_luong_stats(),
        }

    def _get_nhan_vien_stats(self):
        """Get employee statistics"""
        NhanVien = self.env['nhan_su.nhan_vien']
        
        total = NhanVien.search_count([])
        dang_lam = NhanVien.search_count([('trang_thai', '=', 'dang_lam')])
        nghi_viec = NhanVien.search_count([('trang_thai', '=', 'nghi_viec')])
        tam_nghi = NhanVien.search_count([('trang_thai', '=', 'tam_nghi')])
        
        return {
            'total': total,
            'dang_lam': dang_lam,
            'nghi_viec': nghi_viec,
            'tam_nghi': tam_nghi,
        }

    def _get_cham_cong_stats(self):
        """Get attendance statistics for today"""
        ChamCong = self.env['cham.cong.record']
        today = date.today()
        
        today_records = ChamCong.search([
            ('ngay_cham_cong', '=', today)
        ])
        
        co_mat = ChamCong.search_count([
            ('ngay_cham_cong', '=', today),
            ('trang_thai', '=', 'co_mat')
        ])
        
        vang_mat = ChamCong.search_count([
            ('ngay_cham_cong', '=', today),
            ('trang_thai', '=', 'vang_mat')
        ])
        
        di_tre = ChamCong.search_count([
            ('ngay_cham_cong', '=', today),
            ('trang_thai', '=', 'di_tre')
        ])
        
        ve_som = ChamCong.search_count([
            ('ngay_cham_cong', '=', today),
            ('trang_thai', '=', 've_som')
        ])
        
        nghi_phep = ChamCong.search_count([
            ('ngay_cham_cong', '=', today),
            ('trang_thai', '=', 'nghi_phep')
        ])
        
        return {
            'total': len(today_records),
            'co_mat': co_mat,
            'vang_mat': vang_mat,
            'di_tre': di_tre,
            've_som': ve_som,
            'nghi_phep': nghi_phep,
        }

    def _get_tinh_luong_stats(self):
        """Get salary statistics for current month"""
        TinhLuong = self.env['tinh.luong.record']
        
        # Current month format: MM/YYYY
        current_month = datetime.now().strftime('%m/%Y')
        
        month_records = TinhLuong.search([
            ('thang_nam', '=', current_month)
        ])
        
        no_tao = TinhLuong.search_count([
            ('thang_nam', '=', current_month),
            ('trang_thai', '=', 'no_tao')
        ])
        
        da_duyet = TinhLuong.search_count([
            ('thang_nam', '=', current_month),
            ('trang_thai', '=', 'da_duyet')
        ])
        
        da_thanh_toan = TinhLuong.search_count([
            ('thang_nam', '=', current_month),
            ('trang_thai', '=', 'da_thanh_toan')
        ])
        
        # Calculate total salary
        total_luong = sum(month_records.mapped('luong_thuc_nhan'))
        
        return {
            'total': len(month_records),
            'no_tao': no_tao,
            'da_duyet': da_duyet,
            'da_thanh_toan': da_thanh_toan,
            'total_luong': total_luong,
            'current_month': current_month,
        }