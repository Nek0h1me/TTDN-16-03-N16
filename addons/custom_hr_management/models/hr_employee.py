from odoo import models, fields

class CustomHREmployee(models.Model):
    _name = 'custom.hr.employee'
    _description = 'Thông tin nhân viên'

    name = fields.Char(string='Họ và Tên', required=True)
    employee_code = fields.Char(string='Mã nhân viên', required=True)
    birthday = fields.Date(string='Ngày sinh')
    gender = fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], string='Giới tính', default='male')
    
    # Các trường để liên kết với quán Bar
    department = fields.Selection([
        ('bar', 'Quầy Bar'),
        ('kitchen', 'Bếp'),
        ('service', 'Phục vụ'),
        ('admin', 'Quản lý')
    ], string='Bộ phận', default='service')
    
    phone = fields.Char(string='Số điện thoại')
    email = fields.Char(string='Email')
    image = fields.Binary(string='Ảnh chân dung')