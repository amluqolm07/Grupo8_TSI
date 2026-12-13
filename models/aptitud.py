# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Aptitud(models.Model):
    _inherit = 'hr.skill'

    descripcion = fields.Text(string="Descripción")

    requisito_ids = fields.Many2many('rrhh_upo.requisito', string="Requisitos que exigen la aptitud")


    @api.constrains('name')
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z].{1,49}$", nombre):
                raise ValidationError("El nombre debe empezar por letra, máximo 50 caracteres.")

    @api.constrains('descripcion')
    def _check_descripcion(self):
        for record in self:
            descripcion = (record.descripcion or "").strip()
            if descripcion and not 10 <= len(descripcion) <= 500:
                raise ValidationError("La descripción debe tener entre 10 y 500 caracteres.")

    @api.constrains('skill_type_id')
    def _check_max_por_tipo(self):
        for record in self:
            if len(record.skill_type_id.skill_ids) > 50:
                raise ValidationError("No puede haber más de 50 aptitudes del mismo tipo.")

    @api.constrains('skill_type_id')
    def _check_tipo_activo(self):
        for record in self:
            if not record.skill_type_id.active:
                raise ValidationError(f"No se pueden asignar aptitudes al tipo {record.skill_type_id.name} porque no esta activo.")

    @api.onchange('skill_type_id')
    def _onchange_skill_type_id(self):
        if self.requisito_ids:
            return {'warning': {
                'title': 'Cambio de tipo',
                'message': f"Esta aptitud está en {len(self.requisito_ids)} requisito(s)."}
                }

    def action_quitar_requisitos(self):
        for record in self:
            record.write({'requisito_ids': [(5, 0, 0)]})

    def action_print_aptitud(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_aptitud_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_aptitud_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_aptitud_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_aptitud_template'."
            )
        return report.report_action(self)