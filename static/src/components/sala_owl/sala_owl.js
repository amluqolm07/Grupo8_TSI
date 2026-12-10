/** @odoo-module **/
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class SalaOwl extends Component {
    static template = "RRHH_UPO.SalaOwl";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({ salas: [] });

        onWillStart(async () => {
            this.state.salas = await this.orm.searchRead(
                "rrhh_upo.sala",
                [],
                ["name", "iNumero", "iPlanta", "iAforo", "fSuperficie", "sEstado"]
            );
        });
    }

    async cambiarEstadoSala(sala, ev) {
        const nuevoEstado = ev.target.value;
        await this.orm.write("rrhh_upo.sala", [sala.id], { sEstado: nuevoEstado || false });
        sala.sEstado = nuevoEstado;
        this.notification.add(`${sala.name} marcada como ${nuevoEstado || "sin estado"}`, { type: "success" });
    }
}

registry.category("actions").add("rrhh_upo.sala_owl_action", SalaOwl);