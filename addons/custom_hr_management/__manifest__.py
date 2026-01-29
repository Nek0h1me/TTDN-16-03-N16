{
    'name': 'Quản lý Nhân sự Quán Bar',
    'version': '1.0',
    'summary': 'Quản lý thông tin nhân viên cho đề tài quán Bar',
    'category': 'Human Resources',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/hr_employee_views.xml',
    ],
    'installable': True,
    'application': True,
}