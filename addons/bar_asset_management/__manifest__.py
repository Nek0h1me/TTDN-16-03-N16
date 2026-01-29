{
    'name': 'Quản lý Tài sản Quán Bar',
    'version': '1.0',
    'summary': 'Quản lý thiết bị và loại tài sản trong Bar',
    'category': 'Inventory',
    'author': 'Your Name',
    'depends': ['base', 'custom_hr_management'], # Liên kết với module nhân sự
    'data': [
        'security/ir.model.access.csv',
        'views/bar_asset_views.xml',
    ],
    'installable': True,
    'application': True,
}