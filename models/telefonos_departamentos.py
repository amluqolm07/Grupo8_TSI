# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Telefonos_Departamentos(models.Model):
    
    _name = 'rrhh_upo.telefonos_departamentos'
    _description = 'Teléfonos de los Departamentos'
    
    name = fields.Char(string='numero', help = "numero de telefono sin ", required=True)
    prefijo = fields.Integer('Prefijo', default=34, required=True)
    
    departamento_id = fields.Many2one('rrhh_upo.departamento', string='Departamento', required=True)
    
    
    @api.constrains('name', 'prefijo')
    def _check_telefono(self):
        for record in self:
            if not record.name.isdigit():
                raise ValidationError("El número de teléfono debe contener solo números.")
            if record.prefijo < 1 or record.prefijo > 999:
                raise ValidationError("El prefijo debe tener entre 1 y 3 digitos.")
            if record.prefijo == 34: # En españa los números son de 9 digitos todods
                if len(str(record.name)) != 9:
                    raise ValidationError("Un teléfono de españa está compuesto por 9 dígitos.")
            elif len(str(record.prefijo)) + len(record.name) > 15: #Los numeros de tléfono enteros no pueden superar los 15 dígitos
                raise ValidationError("El número de teléfono y el prefijo no pueden superar los 15 dígitos.")
            
    
    @api.onchange('name')
    def _onchange_name(self):
       if self.name:
           self.name = str(self.name).replace(" ", "").replace("-", "")