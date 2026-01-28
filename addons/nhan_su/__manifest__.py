# -*- coding: utf-8 -*-
{
    'name': "Quản Lý Nhân Sự",

    'summary': "Module quản lý nhân sự",

    'description': """
        Module quản lý thông tin nhân viên
        - Quản lý hồ sơ nhân viên
        - Quản lý hợp đồng lao động
        - Tích hợp với module chấm công và tính lương
    """,

    'author': "Your Company",
    'website': "http://www.yourcompany.com",

    'category': 'Human Resources',
    'version': '1.0',

    'depends': ['base', 'hr'],

    'data': [
        'security/ir.model.access.csv',
        'views/nhan_vien.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}