# -*- coding: utf-8 -*-
{
    'name': "RRHH UPO",

    'summary': "Gestion del modulo de Recursos Humanos para la UPO",

    'description': """En este modulo se gestionan solicitudes en base a ofertas de empleo asi como contratos, 
    nominas y rendimiento general de empleados de la UPO.""",

    'author': "Grupo 8",
    'website': "https://www.upo.es",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Human Resources',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/identificable/permiso_views.xml',
        
        'views/identificable/rol_views.xml',
        'views/personal/persona_views.xml',
        'views/identificable/usuario_views.xml',
        'views/personal/empleado_views.xml',
        'views/personal/alumno_views.xml',
        'views/personal/personal_docente_investigador_views.xml',
        'views/personal/personal_rrhh_views.xml',
        'views/personal/personal_externo_views.xml',
        'views/personal/personal_tecnico_views.xml',
        #Demos por aqui
    ],
    
    # only loaded in demonstration mode
    'demo': [
        #'demo/demo.xml',
    ],
    
    'application': True,
}

