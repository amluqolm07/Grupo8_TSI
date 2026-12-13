
# -*- coding: utf-8 -*-

from odoo import models, fields, api

class PersonalTecnico(models.Model):
    _inherits = {'rrhh_upo.empleado' : 'empleado_id'}
    _name = 'rrhh_upo.personal_tecnico'
    _description = 'Personal Técnico Evaluador'
    
    empleado_id = fields.Many2one('rrhh_upo.empleado', string='Empleado Relacionado', required=True, index=True)
    
    entrevista_ids = fields.Many2many('rrhh_upo.entrevista', string='Entrevistas')
    
    sEspecialidad = fields.Char(string='Especialidad Técnica')
    bDisponible = fields.Boolean(string='Disponible para Entrevistas', default=True, required=True)
    iEntrevistas = fields.Integer(string='Entrevistas Asignadas', compute='_compute_entrevistas', readonly=True, store=False)
    sNivelExperiencia = fields.Selection([('junior', 'Junior'),
                                          ('medio', 'Nivel Medio'),
                                          ('senior', 'Senior'),
                                          ('lead', 'Avanzado')], required=True)
    
    
    @api.depends('entrevista_ids')
    def _compute_entrevistas(self):
        
        for record in self:
            if record.entrevista_ids:
                record.iEntrevistas = len(record.entrevista_ids)
            
            else:
                record.iEntrevistas = 0
                
                
    def btn_ver_calendario_entrevistas(self):
        return {'name': 'Calendario de Entrevistas', 
                'type': 'ir.actions.act_window', 
                'res_model': 'rrhh_upo.entrevista', 
                'view_mode': 'calendar,list,form',
                'views': [(self.env.ref('rrhh_upo.entrevista_calendar_view').id, 'calendar'), 
                            (False, 'list'), 
                            (False, 'form')], 
                'domain': [('id', 'in', self.entrevista_ids.ids)], 
                'context': {'default_mode': 'month'},
                'target': 'current'}
