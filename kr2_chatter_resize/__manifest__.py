# -*- coding: utf-8 -*-
{
    'name': 'Chatter Resize',
    'summary': 'Resizable backend chatter panel for Odoo 19',
    'description': '''
Chatter Resize adds a draggable resize handle to the Odoo backend chatter panel.

The main form area automatically expands or contracts as the chatter panel width changes.
This module is for the Odoo backend web client and does not modify Website pages.
    ''',
    'version': '19.0.1.0.9',
    'category': 'Productivity',
    'author': 'KR Squared, Inc.',
    'maintainer': 'KR Squared, Inc.',
    'website': 'https://www.kr2inc.com',
    'support': 'support@kr2inc.com',
    'license': 'LGPL-3',
    'depends': ['web', 'mail'],
    'data': ['views/menu.xml'],
    'assets': {
        'web.assets_backend': [
            'kr2_chatter_resize/static/src/js/chatter_resize.js',
        ],
    },
    'images': [
        'static/description/banner_screenshot.png',
        'static/description/chatter_resize_before.png',
        'static/description/chatter_resize_after.png',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
