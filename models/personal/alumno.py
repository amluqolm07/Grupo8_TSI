
# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import UserError
from datetime import date

class Alumno(models.Model):
    _inherits = {'rrhh_upo.persona' : 'persona_id'}
    _name = 'rrhh_upo.alumno'
    _description = 'Alumno de la UPO'
    
    persona_id = fields.Many2one('rrhh_upo.persona', string='Persona Relacionada', required=True, index=True)
    
    expediente_ids = fields.One2many('rrhh_upo.expediente', string='Expediente', inverse_name='alumno_id') 
    
    sesion_ids = fields.Many2many('rrhh_upo.sesion', string='Sesiones')
    
    sGradosMatriculado = fields.Char(string='Grados', help='Grados en los que está matriculado.', compute='_compute_grados_matriculado', readonly=True, store=True)
    bDiscapacidad = fields.Boolean(string='Discapacidad', required=True)
    active = fields.Boolean(string='Estudiante Activo', default=True, required=True, readonly=True)
    sTipoAcceso = fields.Selection([('EBAU', 'Selectividad'),
                                    ('CFGS', 'Ciclo Formativo')], string='Tipo de Acceso')
    
    
    def btn_bloquear(self):
            
        for record in self:
            if record.active:
                record.active = False
                
            else:
                raise UserError('El alumno no estaba en activo.')
    
    
    def btn_desbloquear(self):
        
        for record in self:
            if not record.active:
                record.active = True
                
            else:
                raise UserError('El alumno ya estaba en activo.')
    
    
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
    
    
    @api.depends('expediente_ids', 'expediente_ids.matricula_ids', 
                 'expediente_ids.matricula_ids.fecha_matricula', 
                 'expediente_ids.matricula_ids.matricula_contiene_asignatura_ids',
                 'expediente_ids.matricula_ids.matricula_contiene_asignatura_ids.asignatura_id',
                 'expediente_ids.matricula_ids.matricula_contiene_asignatura_ids.asignatura_id.grado_id',
                 'expediente_ids.matricula_ids.matricula_contiene_asignatura_ids.asignatura_id.grado_id.nombre')
    def _compute_grados_matriculado(self):
        hoy = fields.Date.today()
                
        if hoy.month >= 9:
            inicio_curso = date(hoy.year, 9, 1)
            fin_curso = date((hoy.year + 1), 7, 31)
        
        else:
            inicio_curso = date((hoy.year - 1), 9, 1)
            fin_curso = date(hoy.year, 7, 31)
        
        for record in self:
            if record.expediente_ids:
                grados = set()
                
                for expediente in record.expediente_ids:
                    if expediente.matricula_ids:
                        
                        for matricula in expediente.matricula_ids:
                            if inicio_curso <= matricula.fecha_matricula <= fin_curso:
                                
                                for asignatura_contenida in matricula.matricula_contiene_asignatura_ids:
                                    if asignatura_contenida.asignatura_id in asignatura_contenida:
                                        asignatura = asignatura_contenida.asignatura_id
                                        
                                        if asignatura.grado_id:                                  
                                            grados.add(asignatura.grado_id.nombre)
                
                record.sGradosMatriculado = ', '.join(sorted(grados)) if grados else ''
            
            else:
                record.sGradosMatriculado = 'Sin grados'
    