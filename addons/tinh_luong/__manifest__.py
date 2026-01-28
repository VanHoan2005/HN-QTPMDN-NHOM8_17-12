# -*- coding: utf-8 -*-
{
    'name': "Tính Lương",
    'version': '1.0.0',
    'category': 'Human Resources',
    'author': "Your Company",
    'website': "http://www.yourcompany.com",
    'summary': "Module tính lương nhân viên",
    'description': """
        Module tính lương và quản lý bảng lương
        - Tính toán lương dựa trên chấm công
        - Quản lý các khoản trừ và thưởng
        - Xuất bảng lương
        - Báo cáo lương
    """,
    'depends': ['base', 'hr', 'nhan_su', 'cham_cong'],

    'data': [
        'security/ir.model.access.csv',
        'views/cac_khoan_tru_views.xml',
        'views/tinh_luong_record_views.xml',
        'views/menu.xml',
        'reports/bang_luong_report.xml',
        'reports/bang_luong_template.xml',
    ],

    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}