/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class ResumenInvestigacion extends Component {
    setup() {
        this.state = useState({
            investigaciones: [],
            enProceso: 0,
            finalizadas: 0,
            canceladas: 0,
            totalFinanciado: 0,
        })
        this.orm = useService("orm")

        onWillStart(async () => {
            await this.cargarDatos()
        })
    }

    async cargarDatos() {
        // Leemos las investigaciones con los campos que necesitamos
        const investigaciones = await this.orm.searchRead(
            "rrhh_upo.investigacion", [], ["name", "estado", "fecha_inicio", "fecha_fin"]
        )
        // Solo las financiaciones concedidas
        const financiaciones = await this.orm.searchRead(
            "rrhh_upo.financiacion", [["estado", "=", "concedida"]], ["importe"]
        )

        this.state.investigaciones = investigaciones
        this.state.enProceso = investigaciones.filter(i => i.estado === "en_proceso").length
        this.state.finalizadas = investigaciones.filter(i => i.estado === "finalizada").length
        this.state.canceladas = investigaciones.filter(i => i.estado === "cancelada").length

        let total = 0
        for (const f of financiaciones) {
            total += f.importe
        }
        this.state.totalFinanciado = total
    }
}

ResumenInvestigacion.template = 'rrhh_upo.ResumenInvestigacion';
registry.category('actions').add('rrhh_upo.action_resumen_investigacion', ResumenInvestigacion);