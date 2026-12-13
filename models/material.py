# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Material(models.Model):
    _name = 'rrhh_upo.material'
    _description = 'Material de la Oferta de Empleo'

    name = fields.Char(string="Material", required=True)
    state = fields.Selection([('disponible', 'Disponible'), ('no disponible', 'No Disponible')], string="Estado", default='disponible', required=True)
    cantidad = fields.Integer(string="Cantidad", default=1)
    descriptor = fields.Text(string="Especificaciones / Instrucciones / Observaciones",
                            help='Detalla aquí las características técnicas, instrucciones y estado o condiciones de entrega de este material para la oferta.')

    oferta_empleo_id = fields.Many2one('rrhh_upo.oferta_empleo',string="Oferta de Empleo")

    _sql_constraints = [
        ('name_uniq', 'UNIQUE(name)', 'Ya existe un material con ese nombre.')]


    @api.constrains('name')
    def _check_nombre_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id)]).mapped('name')
            for o in otros:
                if o.strip().lower() == record.name.strip().lower():
                    raise ValidationError("Ya existe un material con ese nombre.")

    @api.constrains("name")
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z].{2,}$", nombre):
                raise ValidationError(
                    "El nombre debe al menos tener 3 caracteres empezando por letra."
                )

    @api.constrains('cantidad')
    def _check_cantidad(self):
        for record in self:
            if not 1 <= record.cantidad <= 3000:
                raise ValidationError("La cantidad debe estar entre 1 y 3000 unidades.")

    @api.constrains('cantidad', 'descriptor')
    def _check_descriptor_pedido_grande(self):
        for record in self:
            if record.cantidad > 100 and len((record.descriptor or '').strip()) < 20:
                raise ValidationError( "Si supera las 100 unidades, indique las especificaciones (al menos 20 caracteres).")

    @api.onchange('cantidad')
    def _onchange_cantidad(self):
        if self.oferta_empleo_id and self.cantidad > self.oferta_empleo_id.iVacantes:
            return {'warning': {
                'title': 'Más unidades que vacantes',
                'message': f"Justificar en las especificaciones."}
                }

    @api.onchange('state')
    def _onchange_state(self):
        if self.state == 'no disponible' and self.oferta_empleo_id:
            self.oferta_empleo_id = False
            return {
                'warning': {
                    'title': 'Material No Disponible',
                    'message': 'Se desasociarán todas las clases del material no disponible.'
                }
            }

    def action_reponer50(self):
        for record in self:
            record.write({'cantidad': record.cantidad + 50})

    def action_print_material(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_material_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_material_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_material_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_material_template'."
            )
        return report.report_action(self)