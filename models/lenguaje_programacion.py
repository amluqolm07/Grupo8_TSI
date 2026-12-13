# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class LenguajeProgramacion(models.Model):
    _name = 'rrhh_upo.lenguaje_programacion'
    _description = 'Lenguaje de programación'

    name = fields.Char(string="Lenguaje", required=True)
    requisito_ids = fields.One2many('rrhh_upo.requisito_lenguaje_programacion', 'lenguaje_programacion_id', string="Requisitos que lo incluyen")
    proposito_id = fields.Many2one('rrhh_upo.proposito',string="Propósito")

    _sql_constraints = [
        ('name_uniq', 'UNIQUE(name)', 'Ya existe un lenguaje con ese nombre.')]

    @api.constrains('name')
    def _check_nombre_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id)]).mapped('name')
            for o in otros:
                if o.strip().lower() == record.name.strip().lower():
                    raise ValidationError("Ya existe un lenguaje con ese nombre.")

    @api.constrains('name')
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z][\w /+-().]{0,29}$", nombre):
                raise ValidationError("El nombre debe empezar por letra, máximo 30 caracteres y solo puede incluir  los símbolos + - () . ")

    @api.constrains('proposito_id')
    def _check_max_proposito(self):
        for record in self:
            if self.search_count([('proposito_id', '=', record.proposito_id.id)]) > 20:
                raise ValidationError("No puede haber más de 20 lenguajes con el mismo propósito.")

    @api.constrains('requisito_ids')
    def _check_max_requisitos(self):
        for record in self:
            if len(record.requisito_ids) > 30:
                raise ValidationError("Un lenguaje no puede estar en más de 30 requisitos.")

    @api.onchange('proposito_id')
    def _onchange_proposito(self):
        if self.requisito_ids:
            return {'warning': {
                'title': 'Cambio de propósito',
                'message': f"Este lenguaje está en {len(self.requisito_ids)} requisitos."}
                }

    def action_quitar_requisitos(self):
        for record in self:
            record.write({'requisito_ids': [(5, 0, 0)]})

    def action_print_lenguaje(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_lenguaje_programacion_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_lenguaje_programacion_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_lenguaje_programacion_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_lenguaje_programacion_template'."
            )
        return report.report_action(self)