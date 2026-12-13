/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class EventosComponent extends Component {

    setup() {
        this.state = useState({
            evento: {
                sTitulo: "",
                dFechaInicio: "",
                dFechaFin: "",
                sDescripcion: "",
                sUbicacion: ""
            },
            eventoList: [],
            isEdit: false,
            activeId: false,
        });

        this.orm = useService("orm");
        this.model = "rrhh_upo.evento";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllEventos();
        });
    }

    async getAllEventos() {
        this.state.eventoList = await this.orm.searchRead(
            this.model,
            [],
            [
                "name",
                "sTitulo",
                "dFechaInicio",
                "dFechaFin",
                "sDescripcion",
                "sUbicacion"
            ]
        );
    }

    formatDateForInput(date) {
        if (!date) return "";
        return date.replace(" ", "T").slice(0, 16);
    }

    formatDateForOdoo(date) {
        if (!date) return false;
        return date.replace("T", " ") + ":00";
    }

    addEvento() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    editEvento(evento) {
        this.state.activeId = evento.id;
        this.state.isEdit = true;

        this.state.evento = {
            sTitulo: evento.sTitulo,
            dFechaInicio: this.formatDateForInput(
                evento.dFechaInicio
            ),
            dFechaFin: this.formatDateForInput(
                evento.dFechaFin
            ),
            sDescripcion: evento.sDescripcion || "",
            sUbicacion: evento.sUbicacion
        };
    }

    async saveEvento() {
        const evento = this.state.evento;

        if (!evento.sTitulo.trim() ||
            !evento.dFechaInicio ||
            !evento.dFechaFin ||
            !evento.sUbicacion.trim()) {
            alert("Debes rellenar todos los campos obligatorios");
            return;
        }

        if (new Date(evento.dFechaFin) <=
            new Date(evento.dFechaInicio)) {
            alert("La fecha de finalización debe ser posterior a la fecha de inicio");
            return;
        }

        const valores = {
            sTitulo: evento.sTitulo.trim(),
            dFechaInicio: this.formatDateForOdoo(
                evento.dFechaInicio
            ),
            dFechaFin: this.formatDateForOdoo(
                evento.dFechaFin
            ),
            sDescripcion: evento.sDescripcion,
            sUbicacion: evento.sUbicacion.trim()
        };

        if (!this.state.isEdit) {
            await this.orm.create(this.model, [valores]);
        } else {
            await this.orm.write(
                this.model,
                [this.state.activeId],
                valores
            );
        }

        const closeBtn = document.querySelector(
            '#eventoModal [data-bs-dismiss="modal"]'
        );

        if (closeBtn) closeBtn.click();

        this.resetForm();
        await this.getAllEventos();

        alert("Evento guardado correctamente");
    }

    resetForm() {
        this.state.evento = {
            sTitulo: "",
            dFechaInicio: "",
            dFechaFin: "",
            sDescripcion: "",
            sUbicacion: ""
        };

        this.state.activeId = false;
        this.state.isEdit = false;
    }

    async deleteEvento(evento) {
        if (!confirm("¿Estás seguro de que quieres eliminar este evento?")) {
            return;
        }

        await this.orm.unlink(this.model, [evento.id]);
        await this.getAllEventos();
    }

    async searchEventos() {
        const text = this.searchInput.el.value;

        this.state.eventoList = await this.orm.searchRead(
            this.model,
            [
                '|',
                ['sTitulo', 'ilike', text],
                ['sUbicacion', 'ilike', text]
            ],
            [
                "name",
                "sTitulo",
                "dFechaInicio",
                "dFechaFin",
                "sDescripcion",
                "sUbicacion"
            ]
        );
    }
}

EventosComponent.template = 'rrhh_upo.EventosComponent';

registry.category('actions').add(
    'rrhh_upo.action_EventosComponent',
    EventosComponent
);
