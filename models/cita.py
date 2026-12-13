# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta, datetime

class Cita(models.Model):

    _name = 'rrhh_upo.cita'
    _description = 'Cita'

    name = fields.Char(string='id', size=7, required=True, help='Rellene el id de la cita (7 carácteres)')
    fDuracion = fields.Float('Duración (h)', default=0.5,required=True)
    sMotivo = fields.Text('Motivo', size=120, required=True)
    dFecha_hora_cita = fields.Datetime('Fecha y hora de la cita',required=True)
    sMedio_concertada = fields.Selection([
        ('email', 'Email'),
        ('telefono', 'Teléfono'),
        ('presencial', 'Presencial'),
    ], 'Medio concertada',required=True)
    dFecha_hora_agendada = fields.Datetime('Fecha y hora agendada',default=fields.Datetime.now(),required=True)
    sEstado = fields.Selection([
            ('pendiente', 'Pendiente'),
            ('finalizada', 'Finalizada'),
            ('cancelada', 'Cancelada'),
        ], 'Estado')
    sConclusion = fields.Text('Conclusión',size=240)

    dFecha_hora_fin = fields.Datetime(string='Fecha y hora fin', compute='_calcular_fecha_hora_fin', store=True)

    empleado_ids = fields.Many2many('rrhh_upo.empleado', string='Empleado')
    tipo_cita_id = fields.Many2one('rrhh_upo.tipo_cita', string='Tipo de la cita')
    sala_id = fields.Many2one('rrhh_upo.sala', string='Sala')

    _sql_constraints = [('Cita_unica', 'unique(name)', 'El id de la cita debe ser unico')]

    # Final = inicio + duración
    @api.depends('dFecha_hora_cita', 'fDuracion')
    def _calcular_fecha_hora_fin(self):
        for record in self:
            if record.dFecha_hora_cita and record.fDuracion:
                record.dFecha_hora_fin = record.dFecha_hora_cita + timedelta(hours=record.fDuracion)
            else:
                record.dFecha_hora_fin = False

    # La cita necesita de mínimo dos empleados
    @api.constrains('empleado_ids')
    def _check_numero_empleados(self):
        for record in self:
            if len(record.empleado_ids) < 2:
                raise ValidationError('Una cita debe contar con al menos 2 empleados asignados')

    # No se empieza antes de reservarse
    @api.constrains('dFecha_hora_cita', 'dFecha_hora_agendada')
    def _check_fechas_coherencia(self):
        for record in self:
            if record.dFecha_hora_agendada and record.dFecha_hora_cita and record.dFecha_hora_agendada > record.dFecha_hora_cita:
                raise ValidationError('La fecha y hora agendada no puede ser posterior a la fecha y hora de la cita')

    # No puede durar menos de 0 horas
    @api.constrains('fDuracion')
    def _check_duracion_positiva(self):
        for record in self:
            if record.fDuracion <= 0:
                raise ValidationError('La duración de la cita debe ser mayor que cero')

    # No puede estar finalizada y no tener conclusión
    @api.constrains('sEstado', 'sConclusion')
    def _check_conclusion_finalizada(self):
        for record in self:
            if record.sEstado == 'finalizada' and not record.sConclusion:
                raise ValidationError('Debe rellenar la conclusión si la cita está finalizada')

    
    # No se sale de las horas de apertura y cierre de la sala
    @api.onchange('sala_id', 'dFecha_hora_cita', 'dFecha_hora_fin')
    def _onchange_horario_sala(self):
        for record in self:
            if record.sala_id and record.dFecha_hora_cita and record.dFecha_hora_fin:
                inicio = record.dFecha_hora_cita
                fin = record.dFecha_hora_fin
                # replace pone a cero hora min seg y microseg del mismo día para restarlo y obtener las horas transcurridas desde medianoche
                hora_inicio = (inicio - inicio.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds() / 3600.0
                hora_fin = (fin - fin.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds() / 3600.0

                for sala in record.sala_id:
                    if hora_inicio < sala.fHora_apertura or hora_fin > sala.fHora_cierre:
                        return {
                            'warning': {
                                'title': 'Horario fuera del rango de la sala',
                                'message': 'La cita está fuera del horario de apertura y cierre de la sala',
                            }
                        }

    # No coinciden en la misma sala en el mismo intervalo de tiempo entrevista, cita o sesión
    @api.onchange('sala_id', 'dFecha_hora_cita', 'dFecha_hora_fin')
    def _onchange_solapamiento_sala(self):
        for record in self:
            if record.sala_id and record.dFecha_hora_cita and record.dFecha_hora_fin:
                for cita in record.sala_id.cita_id:
                    if cita.id != record.id and cita.dFecha_hora_cita and cita.dFecha_hora_fin:
                        if cita.dFecha_hora_cita < record.dFecha_hora_fin and cita.dFecha_hora_fin > record.dFecha_hora_cita:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya esta ocupada en ese intervalo de tiempo',
                                }
                            }

                for entrevista in record.sala_id.entrevista_id:
                    if entrevista.dFecha_hora_inicio and entrevista.dFecha_hora_fin:
                        if entrevista.dFecha_hora_inicio < record.dFecha_hora_fin and entrevista.dFecha_hora_fin > record.dFecha_hora_cita:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya esta ocupada en ese intervalo de tiempo',
                                }
                            }

                for sesion in record.sala_id.sesion_id:
                    if sesion.dFecha_hora_inicio and sesion.dFecha_hora_final:
                        if sesion.dFecha_hora_inicio < record.dFecha_hora_fin and sesion.dFecha_hora_final > record.dFecha_hora_cita:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya esta ocupada en ese intervalo de tiempo',
                                }
                            }

    def action_print_cita(self):
        self.ensure_one()
        report = self.env.ref('RRHH_UPO.action_rrhh_upo_cita_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'RRHH_UPO.report_cita_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'RRHH_UPO.action_rrhh_upo_cita_report' "
                "ni un reporte con report_name='RRHH_UPO.report_cita_template'."
            )
        return report.report_action(self)
    