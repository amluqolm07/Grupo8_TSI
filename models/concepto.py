<<<<<<< HEAD
# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import UserError

class Concepto(models.Model):
    _name = 'rrhh_upo.concepto'
    _description = 'Concepto'
    _rec_name = 'name'

    #Autocalculado 
    name = fields.Char(string='Nombre del concepto',compute='generador_nombre_concepto',store=True)
    sNombre = fields.Char(string='Nombre', size=30, required=True, help='Escribe un nombre para el concepto')
    sDescripcion = fields.Text(string='Descripción')
    #Esto solo se usa si el tipo de concepto no tiene porcentaje. Por defecto va a 0
    fImporteFijo = fields.Float(string='Importe fijo', default=0.0)
    #Autocalculado
    fImporte = fields.Float(string='Importe', compute='calcular_importe', store=True)
    

    tipo_concepto_id = fields.Many2one('rrhh_upo.tipo_concepto','Tipo de concepto',required=True)
    nomina_id = fields.Many2one('rrhh_upo.nomina','Nómina',required=True)
    
    
    _sql_constraints =[('concepto_unico', 'UNIQUE(name)', 'Esta nómina ya tiene un concepto con ese nombre')]


    #Cálculo: Si el tipo de concepto tiene porcentaje, el importe es ese porcentaje del salario bruto. Si no, es el importe fijo
    @api.depends('fImporteFijo', 'nomina_id.fSalarioBruto', 'tipo_concepto_id.fPorcentaje')
    def calcular_importe(self):
        for record in self:
            if record.tipo_concepto_id.fPorcentaje > 0:
                record.fImporte = record.nomina_id.fSalarioBruto * record.tipo_concepto_id.fPorcentaje / 100
            else:
                record.fImporte = record.fImporteFijo

    #Validación: Valido que no este en blanco el nombre
    @api.constrains('sNombre')
    def validar_nombre(self):
        for record in self:
            if not record.sNombre.strip():
                raise models.ValidationError('El nombre no puede estar en blanco')
            
    #Validación: El importe fijo no es negativo, y es funcional con el tipo de concepto
    @api.constrains('fImporteFijo', 'tipo_concepto_id')
    def validar_importe_fijo(self):
        for record in self:
            if record.fImporteFijo < 0:
                raise models.ValidationError('El importe fijo no puede ser negativo')
            if record.tipo_concepto_id.fPorcentaje > 0 and record.fImporteFijo != 0:
                raise models.ValidationError('Este tipo se calcula por porcentaje, deja el importe fijo en 0')
            if record.tipo_concepto_id.fPorcentaje == 0 and record.fImporteFijo <= 0:
                raise models.ValidationError('Este tipo no tiene porcentaje, indica un importe fijo mayor que 0')

    #Construyo el name a partir de sNombre y el nombre de la nomina
    @api.depends('sNombre', 'nomina_id.name')
    def generador_nombre_concepto(self):
        for record in self:
            if record.sNombre and record.nomina_id:
                record.name = f'{record.nomina_id.name} - {record.sNombre}'
            else:
                record.name = False

    def action_print_concepto(self):
              self.ensure_one()
              report = self.env.ref('rrhh_upo.action_concepto_report', raise_if_not_found=False)
              if not report:
                   report = self.env['ir.actions.report'].search(
                        [('report_name', '=', 'rrhh_upo.concepto_template')], limit=1
                   )
              if not report:
                   raise UserError(
                        "No se encontró la acción de informe 'rrhh_upo.action_concepto_report' "
                        "ni un reporte con report_name='rrhh_upo.concepto_template'."
                   )
              return report.report_action(self)
=======
# -*- coding: utf-8 -*-

from odoo import models, fields, api
###

class Concepto(models.Model):
    _name = 'rrhh_upo.concepto'
    _description = 'Concepto'
    _rec_name = 'name'

    #Autocalculado 
    name = fields.Char(string='Nombre del concepto',compute='generador_nombre_concepto',store=True)
    sNombre = fields.Char(string='Nombre', size=30, required=True, help='Escribe un nombre para el concepto')
    sDescripcion = fields.Text()
    #Esto solo se usa si el tipo de concepto no tiene porcentaje. Por defecto va a 0
    fImporteFijo = fields.Float(string='Importe fijo', default=0.0)
    #Autocalculado
    fImporte = fields.Float(string='Importe', compute='calcular_importe', store=True)
    

    tipo_concepto_id = fields.Many2one('rrhh_upo.tipo_concepto','Tipo de concepto',required=True)
    nomina_id = fields.Many2one('rrhh_upo.nomina','Nómina',required=True)
    
    
    _sql_constraints =[('concepto_unico', 'UNIQUE(name)', 'Esta nómina ya tiene un concepto con ese nombre')]


    #Cálculo: Si el tipo de concepto tiene porcentaje, el importe es ese porcentaje del salario bruto. Si no, es el importe fijo
    @api.depends('fImporteFijo', 'nomina_id.fSalarioBruto', 'tipo_concepto_id.fPorcentaje')
    def calcular_importe(self):
        for record in self:
            if record.tipo_concepto_id.fPorcentaje > 0:
                record.fImporte = record.nomina_id.fSalarioBruto * record.tipo_concepto_id.fPorcentaje / 100
            else:
                record.fImporte = record.fImporteFijo

    #Validación: Valido que no este en blanco el nombre
    @api.constrains('sNombre')
    def validar_nombre(self):
        for record in self:
            if not record.sNombre.strip():
                raise models.ValidationError('El nombre no puede estar en blanco')
            
    #Validación: El importe fijo no es negativo, y es funcional con el tipo de concepto
    @api.constrains('fImporteFijo', 'tipo_concepto_id')
    def validar_importe_fijo(self):
        for record in self:
            if record.fImporteFijo < 0:
                raise models.ValidationError('El importe fijo no puede ser negativo')
            if record.tipo_concepto_id.fPorcentaje > 0 and record.fImporteFijo != 0:
                raise models.ValidationError('Este tipo se calcula por porcentaje, deja el importe fijo en 0')
            if record.tipo_concepto_id.fPorcentaje == 0 and record.fImporteFijo <= 0:
                raise models.ValidationError('Este tipo no tiene porcentaje, indica un importe fijo mayor que 0')

    #Construyo el name a partir de sNombre y el nombre de la nomina
    @api.depends('sNombre', 'nomina_id.name')
    def generador_nombre_concepto(self):
        for record in self:
            if record.sNombre and record.nomina_id:
                record.name = f'{record.nomina_id.name} - {record.sNombre}'
            else:
                record.name = False
>>>>>>> origin/master
