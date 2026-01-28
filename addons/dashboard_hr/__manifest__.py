# -*- coding: utf-8 -*-
{
    'name': "Dashboard Quản Lý Nhân Sự",
    'version': '1.0.0',
    'category': 'Human Resources',
    'author': "Your Company",
    'website': "http://www.yourcompany.com",
    'summary': "Dashboard tổng quan quản lý nhân sự",
    'description': """
        Dashboard tổng quan các hoạt động:
        - Thống kê nhân viên
        - Thống kê chấm công
        - Thống kê lương
        - Biểu đồ và báo cáo
    """,
    'depends': [
        'base',
        'hr',
        'nhan_su',
        'cham_cong',
        'tinh_luong',
    ],

    'data': [
        'views/dashboard_views.xml',
        'views/menu.xml',
    ],
    
    'assets': {
        'web.assets_backend': [
            'dashboard_hr/static/src/css/dashboard.css',
        ],
    },
    
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}