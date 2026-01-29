from odoo import models, fields

class BarAssetCategory(models.Model):
    _name = 'bar.asset.category'
    _description = 'Phân loại tài sản'
    
    name = fields.Char(string='Tên loại tài sản', required=True)