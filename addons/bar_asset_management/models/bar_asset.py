from odoo import models, fields, api

class BarAsset(models.Model):
    _name = 'bar.asset'
    _description = 'Thông tin tài sản'

    name = fields.Char(string='Tên tài sản', required=True)
    employee_id = fields.Many2one(
        'custom.hr.employee',
        string='Người chịu trách nhiệm',
        domain=[('department', '=', 'admin')]
    )
    category_id = fields.Many2one('bar.asset.category', string='Loại tài sản')
    
    quantity = fields.Float(string='Số lượng', default=1.0)
    purchase_value = fields.Float(string='Nguyên giá')
    uom_name = fields.Char(string='Đơn vị tính', default='Cái')
    
    # Trường tính toán tổng giá trị
    total_value = fields.Float(string='Tổng giá trị', compute='_compute_total_value', store=True)
    status_note = fields.Text(string='Ghi chú tình trạng')

    @api.depends('quantity', 'purchase_value')
    def _compute_total_value(self):
        for record in self:
            # SỬA LỖI: Chỉ dùng record.quantity (không dùng record.record.quantity)
            record.total_value = record.quantity * record.purchase_value