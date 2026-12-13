# -*- coding: utf-8 -*-
{
    'name': "rrhh_upo",

    'summary': "Gestion del modulo de Recursos Humanos para la UPO",

    'description': """En este modulo se gestionan solicitudes en base a ofertas de empleo asi como contratos, 
    nominas y rendimiento general de empleados de la UPO.
    """,

    'author': "Grupo 8",
    'website': "https://www.upo.es",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Human Resources',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'hr', 'hr_recruitment', 'hr_skills', 'web'],

    # always loaded
    'data': [
        # security
        'security/security.xml',
        'security/ir.model.access.csv',

        # Informes
        'reports/reports.xml',
        'reports/expediente_report.xml',
        'reports/grado_report.xml',
        'reports/departamento_report.xml',
        'reports/financiacion_report.xml',
        'reports/asignatura_report.xml',
        'reports/tipo_cita_report.xml',
        'reports/tipo_entrevista_report.xml',
        'reports/tipo_sesion_report.xml',
        'reports/tipo_sala_report.xml',
        'reports/cita_report.xml',
        'reports/sala_report.xml',
        'reports/entrevista_report.xml',
        'reports/sesion_report.xml',
        'reports/parte_horario_report.xml',
        'reports/historial_laboral_report.xml',
        'reports/concepto_report.xml',
        'reports/contrato_report.xml',
        'reports/evento_report.xml',
        'reports/horario_report.xml',
        'reports/jornada_report.xml',
        'reports/nomina_report.xml',
        'reports/oferta_empleo_report.xml',
        'reports/stand_report.xml',
        'reports/tipo_concepto_report.xml',
        'reports/tipo_contrato_report.xml',

        # Vistas
        'views/entrevista_views.xml',
        'views/historial_laboral_views.xml',
        'views/sala_views.xml',
        'views/sesion_views.xml',
        'views/parte_horario_views.xml',
        'views/cita_views.xml',
        'views/tipo_cita_views.xml',
        'views/tipo_entrevista_views.xml',
        'views/tipo_sala_views.xml',
        'views/tipo_sesion_views.xml',

        'views/requisito_views.xml',
        'views/puesto_trabajo_views.xml',
        'views/titulo_academico_views.xml',
        'views/titulo_idioma_views.xml',
        'views/aptitud_views.xml',
        'views/lenguaje_programacion_views.xml',
        'views/material_views.xml',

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

        'views/tipo_contrato_views.xml',
        'views/contrato_views.xml',
        'views/nomina_views.xml',
        'views/concepto_views.xml',
        'views/tipo_concepto_views.xml',
        'views/evento_views.xml',
        'views/horario_views.xml',
        'views/jornada_views.xml',
        'views/oferta_empleo_views.xml',
        'views/stand_views.xml',

        'views/identificable/permiso_views.xml',
        'views/identificable/rol_views.xml',
        'views/personal/persona_views.xml',
        'views/identificable/usuario_views.xml',
        'views/personal/empleado_views.xml',
        'views/personal/alumno_views.xml',
        'views/personal/personal_docente_investigador_views.xml',
        'views/personal/personal_rrhh_views.xml',
        'views/personal/personal_externo_views.xml',
        'views/personal/personal_tecnico.xml',

        'views/curso_advanced.xml',
        'views/inscripcion_curso_advanced.xml',
        'views/prueba_advanced.xml',
        'views/edificio.xml',
        'views/encuesta.xml',
        'views/ayuda.xml',
        'views/entidad_externa.xml',
        'views/experiencia_laboral.xml',
        'views/historial.xml',
        'views/tipo_curso.xml',

        # OWL
        'views/owl_views.xml',
        'views/menu.xml',

        # Demos
        'demo/rrhh_upo.tipo_cita.csv',
        'demo/rrhh_upo.tipo_sala.csv',
        'demo/rrhh_upo.tipo_entrevista.csv',
        'demo/rrhh_upo.tipo_sesion.csv',
        'demo/rrhh_upo.sala.csv',
        'demo/rrhh_upo.cita.csv',
        'demo/rrhh_upo.entrevista.csv',
        'demo/rrhh_upo.sesion.csv',
        'demo/rrhh_upo.historial_laboral.csv',
        'demo/rrhh_upo.parte_horario.csv',

        'demo/rrhh_upo.tipo_concepto.csv',
        'demo/rrhh_upo.tipo_contrato.csv',
        'demo/rrhh_upo.oferta_empleo.csv',
        'demo/rrhh_upo.evento.csv',
        'demo/rrhh_upo.jornada.csv',
        'demo/rrhh_upo.horario.csv',
        'demo/rrhh_upo.stand.csv',
        'demo/rrhh_upo.contrato.csv',
        'demo/rrhh_upo.nomina.csv',
        'demo/rrhh_upo.concepto.csv',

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
    
  
    'demo': [

    ],
    'assets': {
        'web.assets_backend': [
            'RRHH_UPO/static/src/components/*/*.js',
            'RRHH_UPO/static/src/components/*/*.xml',
            'RRHH_UPO/static/src/components/*/*.scss',
        ],
    },
    'application': True,
}
