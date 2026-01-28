# -*- coding: utf-8 -*-
{
    'name': "Chấm Công",
    'version': '1.0.0',
    'category': 'Human Resources',
    'author': "Your Company",
    'website': "http://www.yourcompany.com",
    'summary': "Module quản lý chấm công nhân viên",
    'description': """
        Module chấm công hàng ngày cho nhân viên
        - Ghi nhận check-in/check-out
        - Quản lý ca làm việc
        - Theo dõi thống kê chấm công
    """,
    'depends': ['base', 'hr'],

    'data': [
        'security/ir.model.access.csv',
        'views/ca_lam_viec_views.xml',
        'views/cham_cong_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}