<<<<<<< HEAD
# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import UserError


class Contrato(models.Model):
    _name = 'rrhh_upo.contrato'
    _description = 'Contrato'
    _rec_name = 'name'

    
    name = fields.Char(string='Referencia', size=10, required=True, help='Introduce una referencia identificativa para el contrato')
    dFechaInicio = fields.Datetime(string='Fecha de inicio', required=True, help='Introduce la fecha de inicio del contrato')
    #Un contrato indefinido no tiene fecha de fin
    dFechaFin = fields.Datetime(string='Fecha de fin',help='Introduce la fecha de finalización del contrato (Un contrato indefinido no tiene fecha de fin)')
    #True = activo y False = finalizado (nos referimos al estado del contrato)
    bActivo = fields.Boolean(string='Activo', default=True)
    fSalarioBase = fields.Float(string='Salario base',required=True, help='Introduce el salario base del contrato')

    tipo_contrato_id = fields.Many2one('rrhh_upo.tipo_contrato','Tipo de contrato',required=True)
    nomina_ids = fields.One2many('rrhh_upo.nomina','contrato_id','Nómina')
    #solicitud_id = fields.Many2one('rrhh_upo.solicitud','Solicitud',required=True)
    #empleado_id = fields.Many2one('rrhh_upo.empleado','Empleado',required=True)
    #parte_horario_ids = fields.One2many('rrhh_upo.parte_horario','contrato_id','Parte Horario')
    
    _sql_constraints =[('contrato_unico', 'UNIQUE(name)', 'Ya existe un contrato con esa referencia')]
    
    #Validación: La referencia no está en blanco
    @api.constrains('name')
    def validar_referencia(self):
        for record in self:
            referencia = record.name.strip()
            if not referencia:
                raise models.ValidationError('La referencia no puede estar en blanco')
            
    
    #Validación: El salario base debe ser mayor que 0
    @api.constrains('fSalarioBase')
    def validar_salario_base(self):
        for record in self:
            if record.fSalarioBase <= 0:
                raise models.ValidationError('El salario base tiene que ser mayor que 0')
            
    #Validación: Validaciones de la lógica de las fechas y su relacion con el tipo de contrato asociado
    @api.constrains('dFechaInicio', 'dFechaFin', 'tipo_contrato_id')
    def validar_fechas(self):
        for record in self:
            if record.dFechaFin and record.dFechaFin <= record.dFechaInicio:
                raise models.ValidationError('La fecha de fin debe ser posterior a la de inicio')
            if record.tipo_contrato_id.name == 'indefinido' and record.dFechaFin:
                raise models.ValidationError('Un contrato indefinido no tiene fecha de fin')
            if record.tipo_contrato_id.name != 'indefinido' and not record.dFechaFin:
                raise models.ValidationError('Un contrato no indefinido necesita fecha de fin')

    #Validación: Un contrato con fecha de fin ya caducada no puede seguir activo
    @api.constrains('bActivo', 'dFechaFin')
    def validar_estado(self):
        for record in self:
            if record.bActivo and record.dFechaFin and record.dFechaFin < fields.Datetime.now():
                raise models.ValidationError('Un contrato cuya fecha de fin ya pasó no puede seguir marcado como activo')

    def action_print_contrato(self):
                  self.ensure_one()
                  report = self.env.ref('rrhh_upo.action_contrato_report', raise_if_not_found=False)
                  if not report:
                       report = self.env['ir.actions.report'].search(
                            [('report_name', '=', 'rrhh_upo.contrato_template')], limit=1
                       )
                  if not report:
                       raise UserError(
                            "No se encontró la acción de informe 'rrhh_upo.action_contrato_report' "
                            "ni un reporte con report_name='rrhh_upo.contrato_template'."
                       )
                  return report.report_action(self)
=======
# -*- coding: utf-8 -*-

from odoo import models, fields, api
###

class Contrato(models.Model):
    _name = 'rrhh_upo.contrato'
    _description = 'Contrato'
    _rec_name = 'name'

    
    name = fields.Char(string='Referencia', size=10, required=True, help='Introduce una referencia identificativa para el contrato')
    dFechaInicio = fields.Datetime(string='Fecha de inicio', required=True, help='Introduce la fecha de inicio del contrato')
    #Un contrato indefinido no tiene fecha de fin
    dFechaFin = fields.Datetime(string='Fecha de fin',help='Introduce la fecha de finalización del contrato (Un contrato indefinido no tiene fecha de fin)')
    #True = activo y False = finalizado (nos referimos al estado del contrato)
    bActivo = fields.Boolean(string='Activo', default=True)
    fSalarioBase = fields.Float(string='Salario base',required=True, help='Introduce el salario base del contrato')

    tipo_contrato_id = fields.Many2one('rrhh_upo.tipo_contrato','Tipo de contrato',required=True)
    nomina_ids = fields.One2many('rrhh_upo.nomina','contrato_id','Nómina')
    solicitud_id = fields.Many2one('rrhh_upo.solicitud','Solicitud',required=True)
    empleado_id = fields.Many2one('rrhh_upo.empleado','Empleado',required=True)
    parte_horario_ids = fields.One2many('rrhh_upo.parte_horario','contrato_id','Parte Horario')
    
    _sql_constraints =[('contrato_unico', 'UNIQUE(name)', 'Ya existe un contrato con esa referencia')]
    
    #Validación: La referencia no está en blanco
    @api.constrains('name')
    def validar_referencia(self):
        for record in self:
            referencia = record.name.strip()
            if not referencia:
                raise models.ValidationError('La referencia no puede estar en blanco')
            
    
    #Validación: El salario base debe ser mayor que 0
    @api.constrains('fSalarioBase')
    def validar_salario_base(self):
        for record in self:
            if record.fSalarioBase <= 0:
                raise models.ValidationError('El salario base tiene que ser mayor que 0')
            
    #Validación: Validaciones de la lógica de las fechas y su relacion con el tipo de contrato asociado
    @api.constrains('dFechaInicio', 'dFechaFin', 'tipo_contrato_id')
    def validar_fechas(self):
        for record in self:
            if record.dFechaFin and record.dFechaFin <= record.dFechaInicio:
                raise models.ValidationError('La fecha de fin debe ser posterior a la de inicio')
            if record.tipo_contrato_id.name == 'indefinido' and record.dFechaFin:
                raise models.ValidationError('Un contrato indefinido no tiene fecha de fin')
            if record.tipo_contrato_id.name != 'indefinido' and not record.dFechaFin:
                raise models.ValidationError('Un contrato no indefinido necesita fecha de fin')

    #Validación: Un contrato con fecha de fin ya caducada no puede seguir activo
    @api.constrains('bActivo', 'dFechaFin')
    def validar_estado(self):
        for record in self:
            if record.bActivo and record.dFechaFin and record.dFechaFin < fields.Datetime.now():
                raise models.ValidationError('Un contrato cuya fecha de fin ya pasó no puede seguir marcado como activo')
>>>>>>> origin/master
