
from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

import re

class PersonalDocenteInvestigador(models.Model):
    _inherits = {'rrhh_upo.empleado' : 'empleado_id'}
    _name = 'rrhh_upo.personal_docente_investigador'
    _description = 'Personal Docente Investigador'
    
    grado_ids = fields.Many2many('rrhh_upo.grado', string='Grados')
    investigacion_ids = fields.Many2many('rrhh_upo.investigacion', string='Investigaciones')
    
    sesion_ids = fields.One2many('rrhh_upo.sesion', string='Sesiones', inverse_name='personal_docente_investigador_id') 
    encuesta_ids = fields.One2many('rrhh_upo.encuesta', string='Encuestas', inverse_name='personal_docente_investigador_id') 
    
    sDespacho = fields.Char(string='Despacho', required=True)
    iInvestigaciones = fields.Integer(string='Total de Investigaciones', compute='_compute_investigaciones', readonly=True, store=False)
    fNotaMedia = fields.Float(string='Nota Media de Encuestas', compute='_compute_nota_media', readonly=True, store=False)
    fHorasCurso = fields.Float(string='Horas de Docencia en este Curso', compute='_compute_horas_curso', readonly=True, store=False)
    sArea = fields.Selecion([('computacion', 'Ciencia de la Computación'),
                             ('ia', 'Inteligencia Artificial'),
                             ('sistemas', 'Lenguajes y Sistemas Informáticos'),
                             ('computadores', 'Arquitectura y Tecnología de Computadores'),
                             ('estadistica', 'Estadística'),
                             ('matematica', 'Matemática Aplicada'),
                             ('economia', 'Economía Financiera y Contabilidad'),
                             ('empresa', 'Organización de Empresas'),
                             ('derecho', 'Derecho Administrativo')], string='Área de Conocimiento', required=True)
    sCategoria = fields.Selection([('catedratico', 'Catedrático'),
                                   ('titular', 'Profesor Titular'),
                                   ('asociado', 'Profesor Asociado'),
                                   ('ayudante', 'Profesor Ayudante'),
                                   ('sustituto', 'Profesor Sustituto')], string='Categoría de Personal Docente', required=True)
    
    
    @api.constrains('sDespacho')
    def _check_despacho(self):
        regex = r"^\d{1,2}\.\d{1,2}\.\d{1,2}$"
        
        for record in self:
            if record.sDespacho:
                if not record.sDespacho.strip():
                    raise ValidationError('El despacho no puede contener solo espacios.')
                                            
                if not re.match(regex, record.sDespacho):
                    raise ValidationError('Formato del despacho no es valido (Ej.: XX.XX.XX).')
    
    
    @api.depends('investigacion_ids')
    def _compute_investigaciones(self):
        
        for record in self:
            if record.investigacion_ids:
                record.iInvestigaciones = len(record.investigacion_ids)
            
            else:
                record.iInvestigaciones = 0
    
    
    @api.depends('encuesta_ids', 'encuesta_ids.iResultado')
    def _compute_nota_media(self):
        
        for record in self:
            total = 0
            
            if record.encuesta_ids:
                
                for encuesta in record.encuesta_ids:
                    total += encuesta.iResultado
                    
                record.fNotaMedia = total / len(record.encuesta_ids)
            
            else:
                record.fNotaMedia = 0.0
    
    
    @api.depends('sesion_ids', 'sesion_ids.dFecha_hora_inicio', 'sesion_ids.fDuracion')
    def _compute_horas_curso(self):
        hoy = fields.Date.today()
        
        if hoy.month >= 9:
            inicio_curso = date(hoy.year, 9, 1)
            fin_curso = date((hoy.year + 1), 7, 31)
        
        else:
            inicio_curso = date((hoy.year - 1), 9, 1)
            fin_curso = date(hoy.year, 7, 31)
            
        for record in self:
            total = 0.0
            
            if record.sesion_ids:
                
                for sesion in record.sesion_ids:
                    
                    if inicio_curso <= sesion.dFecha_hora_inicio <= fin_curso:
                        total += sesion.fDuracion
            
            record.fHorasCurso = total
    
    
    def btn_ver_calendario_sesiones(self):
        return {'name': 'Calendario de Sesiones', 
                'type': 'ir.actions.act_window', 
                'res_model': 'rrhh_upo.sesion', 
                'view_mode': 'calendar,list,form',
                'views': [(self.env.ref('rrhh_upo.sesion_calendar_view').id, 'calendar'), 
                          (False, 'list'), 
                          (False, 'form')], 
                'domain': [('id', 'in', self.sesion_ids.ids)], 
                'context': {'default_mode': 'month'},
                'target': 'current'}
    