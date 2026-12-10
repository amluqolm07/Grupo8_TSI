/** @odoo-module **/
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ParteHorarioOwl extends Component {
    static template = "RRHH_UPO.ParteHorarioOwl";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({ partes: [] });

        onWillStart(async () => {
            this.state.partes = await this.orm.searchRead(
                "rrhh_upo.parte_horario",
                [],
                ["name", "dFecha_hora_entrada", "dFecha_hora_salida", "fHoras_trabajadas", "bValidado", "sIncidencias"]
            );
        });
    }

    async guardarParte(parte) {
        await this.orm.write("rrhh_upo.parte_horario", [parte.id], {
            bValidado: Boolean(parte.bValidado),
            sIncidencias: parte.sIncidencias || false,
        });
        this.notification.add(`Parte ${parte.name} guardado`, { type: "success" });
    }
}

registry.category("actions").add("rrhh_upo.parte_horario_owl_action", ParteHorarioOwl);