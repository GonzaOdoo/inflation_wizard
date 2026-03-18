# -*- coding: utf-8 -*-
{
    'name': "Asiento de inflación",

    'summary': """
        Módulo para realizar asientos de inflación en Argentina.""",

    'description': """
        Este módulo permite realizar asientos de inflación en Argentina, ajustando los valores contables según el índice de inflación correspondiente. Es una herramienta útil para mantener la precisión financiera en un entorno económico inflacionario.
    """,

    'author': "GonzaOdoo",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '1.0',

    # any module necessary for this one to work correctly
    'depends': ['account_accountant','account'],
    # always loaded
    "data": ["security/ir.model.access.csv",
             "data/inflation_adjustment_index.xml",
             "views/inflation_adjustment_index_view.xml",
             "wizard/inflation_adjustment_view.xml",
            ],
}
