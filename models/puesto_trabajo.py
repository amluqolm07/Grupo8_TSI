# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class PuestoTrabajo(models.Model):
    _inherit = 'hr.job'

    categoria_profesional = fields.Char(string="Categoría profesional")
    oferta_empleo_id = fields.Many2one('rrhh_upo.oferta_empleo', string="Ofertas de Empleo")
    empleado_id = fields.Many2one('rrhh_upo.empleado', string="Empleados")

    _sql_constraints = [
    ('name_oferta_uniq', 'UNIQUE(name, oferta_empleo_id, empleado_id)', '')]


    @api.constrains('name', 'department_id')
    def _check_nombre_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id),('department_id', '=', record.department_id.id)]).mapped('name')
            for o in otros:
                if o.strip().lower() == record.name.strip().lower():
                    raise ValidationError("Ya existe un puesto con ese nombre en el mismo departamento.")

    @api.constrains('name')
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z].{5,80}$", nombre):
                raise ValidationError("El nombre debe empezar por letra, minimo 6 caracteres.")

    @api.constrains('categoria_profesional')
    def _check_categoria(self):
        for record in self:
            categoria = (record.categoria_profesional or "").strip()
            if categoria and not re.match(r"^[A-Za-z].{1,19}$", categoria):
                raise ValidationError("La categoría profesional debe empezar por letra, maximo 20 caracteres.")

    @api.constrains('no_of_recruitment')
    def _check_plazas(self):
        for record in self:
            if not 0 <= record.no_of_recruitment <= 50:
                raise ValidationError("Las plazas a contratar deben estar entre 0 y 50.")

    @api.constrains('oferta_empleo_ids')
    def _check_max_ofertas_publicadas(self):
        for record in self:
            publicadas = record.oferta_empleo_ids.filtered(lambda o: o.bPublicada)
            if len(publicadas) > 8:
                raise ValidationError("Un puesto no puede tener más de 8 ofertas publicadas a la vez.")

    @api.onchange('department_id')
    def _onchange_department_id(self):
        if self.oferta_empleo_id:
            return {'warning': {
                'title': 'Cambio de departamento',
                'message': f"Este puesto tiene {len(self.oferta_empleo_id)} ofertas de empleo."}
                }

    def action_cerrar_contratacion(self):
        for record in self:
            record.oferta_empleo_id.write({'bPublicada': False})

    def action_print_puesto_trabajo(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_puesto_trabajo_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_puesto_trabajo_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_puesto_trabajo_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_puesto_trabajo_template'."
            )
        return report.report_action(self)