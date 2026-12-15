# -*- coding: utf-8 -*-
{
    'name': 'HSE Management: Incident Tracker',
    'version': '1.0',
    'category': 'Operations/Health & Safety',
    'summary': 'Advanced HSE Incident Tracker with Automated Risk Matrix and API Gateway',
    'description': """
Health, Safety, and Environment (HSE) Management System
=======================================================
This module provides a comprehensive solution to track and manage safety incidents.

Key Features:
-------------
* Automated Risk Matrix (Probability x Severity).
* Automated Risk Level and Color Indexing.
* Corrective and Preventive Actions (CAPA) tracking.
* REST API Endpoint for external incident reporting (IoT / Mobile).
* Chatter integration for audit trails and activity scheduling.
    """,
    'author': 'Salsabel Hussein Oqbah', 
    'website': 'https://github.com/Salsabel',
    'license': 'LGPL-3',
    'depends': [
        'base', 
        'mail', 
         
    ],
    'data': [
        'data/hse_sequence.xml',
        'data/cron.xml',
        'security/security_groups.xml',
        # 'security/security_rules.xml',
        'security/ir.access.csv',
        
        'views/incident_image_wizard_views.xml',
         'reports/incident_report.xml',
        'views/hse_incident_views.xml',
        'views/hse_incident_kanban_views.xml',
        'views/hse_incident_calendar_views.xml',
        'views/hse_incident_activity_views.xml',
        # 'views/hse_incident_map_views.xml',
       
        
        # 'views/hse_menus.xml',
    ],
    'demo': [
    ],
    'images': ['static/description/icon.svg'],
    'installable': True,
    'application': True,
    'auto_install': False,
}