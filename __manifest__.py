# -*- coding: utf-8 -*-
{
    'name': "RRHH_UPO",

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
    'depends': ['base', 'web'],

    # always loaded
    'data': [
        # security
        'security/security.xml',
        'security/ir.model.access.csv',
        
        # reports
        'reports/reports.xml',
        'reports/expediente_report.xml',
        'reports/grado_report.xml',
        'reports/departamento_report.xml',
        'reports/financiacion_report.xml',
        'reports/asignatura_report.xml',
        
        # views
        'views/asignatura_views.xml',
        'views/departamento_views.xml',
        'views/equipo_investigacion_views.xml',
        'views/expediente_views.xml',
        'views/financiacion_views.xml',
        'views/grado_views.xml',
        'views/investigacion_views.xml',
        'views/matricula_views.xml',
        'views/solicitud_views.xml',
        'views/tipo_investigacion_views.xml',
        'views/owl_views.xml',
        'views/menu.xml',
        
        # demos
        'demo/rrhh_upo.tipo_investigacion.csv',
        'demo/rrhh_upo.grado.csv',
        'demo/rrhh_upo.asignatura.csv',
        'demo/rrhh_upo.departamento.csv',
        'demo/rrhh_upo.telefonos_departamentos.csv',
        'demo/rrhh_upo.equipo_investigacion.csv',
        'demo/rrhh_upo.investigacion.csv',
        'demo/rrhh_upo.financiacion.csv',
        'demo/rrhh_upo.equipo_trabaja_investigacion.csv',
        'demo/rrhh_upo.expediente.csv',
        'demo/rrhh_upo.matricula.csv',
        'demo/rrhh_upo.matricula_contiene_asignatura.csv',
        'demo/rrhh_upo.solicitud.csv',
    ],
    
    'assets': {
        'web.assets_backend': [
            'RRHH_UPO/static/src/components/*/*.js',
            'RRHH_UPO/static/src/components/*/*.xml',
        ],
    },
    
    'application': True,
}

