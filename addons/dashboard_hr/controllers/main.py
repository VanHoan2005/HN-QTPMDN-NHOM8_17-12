# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class HRDashboardController(http.Controller):
    
    @http.route('/hr_dashboard/data', type='json', auth='user')
    def get_dashboard_data(self):
        """API endpoint to get dashboard data"""
        dashboard = request.env['hr.dashboard']
        return dashboard.get_dashboard_data()