
# -*- coding: utf-8 -*-

from odoo import models, fields, api

class PersonalRRHH(models.Model):
    _inherits = {'rrhh_upo.empleado' : 'empleado_id'}
    _name = 'rrhh_upo.personal_rrhh'
    _description = 'Personal de Recursos Humanos'
    
    empleado_id = fields.Many2one('rrhh_upo.empleado', string='Empleado Relacionado', required=True, index=True)
    
    entrevista_ids = fields.Many2many('rrhh_upo.entrevista', string='Entrevistas')
    ayuda_ids = fields.Many2many('rrhh_upo.ayuda', string='Ayuda')
    stand_ids = fields.Many2many('rrhh_upo.stand', string='Stand')
    
    iEntrevistas = fields.Integer(string='Entrevistas Asignadas', compute='_compute_entrevistas', readonly=True, store=False)
    iAyudas = fields.Integer(string='Ayudas Asignadas', compute='_compute_ayudas', readonly=True, store=False)
    iStands = fields.Integer(string='Stands Asignados', compute='_compute_stands', readonly=True, store=False)
    sAreaEspecializacion = fields.Selection([('reclutamiento', 'Atracción y Selección de Talento'),
                                             ('academica', 'Gestión de Ayudas Académicas'),
                                             ('eventos', 'Asistente de Eventos'),
                                             ('general', 'General')], string='Área de Especialización', required=True)
    sNivelIngles = fields.Selection([('b1', 'B1 - Intermedio'),
                                     ('b2', 'B2 - Alto'),
                                     ('c1', 'C1 - Avanzado'),
                                     ('c2', 'C2 - Experto')], string='Nivel de Inglés', required=True)
    
    
    @api.depends('entrevista_ids')
    def _compute_entrevistas(self):
        
        for record in self:
            if record.entrevista_ids:
                record.iEntrevistas = len(record.entrevista_ids)
            
            else:
                record.iEntrevistas = 0
    
    
    @api.depends('ayuda_ids')
    def _compute_ayudas(self):
        
        for record in self:
            if record.ayuda_ids:
                record.iAyudas = len(record.ayuda_ids)
            
            else:
                record.iAyudas = 0

    
    @api.depends('stand_ids')
    def _compute_stands(self):
        
        for record in self:
            if record.stand_ids:
                record.iStands = len(record.stand_ids)
            
            else:
                record.iStands = 0
    
    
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