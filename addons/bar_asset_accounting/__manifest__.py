{
    'name': 'Kế toán Khấu hao Bar',
    'version': '1.0',
    'category': 'Accounting',
    'summary': 'Tự động tính toán khấu hao và liên kết nhân sự',
    'depends': ['base', 'custom_hr_management', 'bar_asset_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/asset_depreciation_views.xml',
    ],
    'installable': True,
    'application': True,
}