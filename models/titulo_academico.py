# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class TituloAcademico(models.Model):
    _inherit = 'hr.recruitment.degree'
    rama = fields.Char(string="Rama", help='Rama de conocimiento a la que pertenece la titulación '
                                        '(por ejemplo: Ingeniería, Ciencias de la Salud, '
                                        'Artes y Humanidades, Ciencias Sociales).')
    requisito_ids = fields.One2many('rrhh_upo.requisito_titulo_academico', 'titulo_academico_id', string="Requisitos con este título académico")
    solicitud_ids = fields.Many2many('rrhh_upo.solicitud','titulo_academico_id', string="Titulos obtenidos por la solicitud", required=True)

    @api.constrains('name')
    def _check_nombre_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id)]).mapped('name')
            for o in otros:
                if o.strip().lower() == record.name.strip().lower():
                    raise ValidationError("Ya existe un título académico con ese nombre.")

    @api.constrains('name')
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z].{4,19}$", nombre):
                raise ValidationError("El nombre debe empezar por letra y tener entre 5 y 20 caracteres.")

    @api.constrains('rama')
    def _check_rama(self):
        for record in self:
            rama = (record.rama or "").strip()
            if rama and not re.match(r"^[A-Za-z].{2,29}$", rama):
                raise ValidationError("La rama debe empezar por letra y tener entre 3 y 30 caracteres.")

    @api.constrains('rama')
    def _check_max_por_rama(self):
        for record in self:
            if record.rama and self.search_count([('rama', '=', record.rama)]) > 30:
                raise ValidationError("No puede haber más de 30 títulos académicos en la misma rama.")

    @api.constrains('requisito_ids')
    def _check_max_requisitos(self):
        for record in self:
            if len(record.requisito_ids) > 30:
                raise ValidationError("Un título académico no puede estar en más de 30 requisitos.")

    @api.onchange('rama')
    def _onchange_rama(self):
        if self.requisito_ids:
            return {'warning': {
                'title': 'Cambio de rama',
                'message': f"Este título está en {len(self.requisito_ids)} requisito(s)."}
                }

    def action_quitar_requisitos(self):
        for record in self:
            record.write({'requisito_ids': [(5, 0, 0)]})

    def action_print_titulo_academico(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_titulo_academico_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_titulo_academico_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_titulo_academico_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_titulo_academico_template'."
            )
        return report.report_action(self)