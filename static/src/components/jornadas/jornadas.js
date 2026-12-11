/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class JornadasComponent extends Component {

    setup() {
        this.state = useState({
            jornada: {
                sTipo: "",
                sObservaciones: "",
                fHorasDiarias: 0,
                oferta_empleo_id: false
            },
            jornadaList: [],
            ofertaList: [],
            isEdit: false,
            activeId: false,
        });

        this.orm = useService("orm");
        this.model = "rrhh_upo.jornada";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllJornadas();
            await this.getOfertas();
        });
    }

    async getAllJornadas() {
        this.state.jornadaList = await this.orm.searchRead(
            this.model,
            [],
            [
                "name",
                "sTipo",
                "sObservaciones",
                "fHorasDiarias",
                "oferta_empleo_id"
            ]
        );
    }

    async getOfertas() {
        this.state.ofertaList = await this.orm.searchRead(
            "rrhh_upo.oferta_empleo",
            [],
            ["name", "sNombrePuesto"]
        );
    }

    addJornada() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    editJornada(jornada) {
        this.state.activeId = jornada.id;
        this.state.isEdit = true;

        this.state.jornada = {
            sTipo: jornada.sTipo,
            sObservaciones: jornada.sObservaciones || "",
            fHorasDiarias: jornada.fHorasDiarias,
            oferta_empleo_id: jornada.oferta_empleo_id
                ? jornada.oferta_empleo_id[0]
                : false
        };
    }

    async saveJornada() {
        const jornada = this.state.jornada;

        if (!jornada.sTipo ||
            !jornada.oferta_empleo_id ||
            !jornada.fHorasDiarias) {
            alert("Debes rellenar todos los campos obligatorios");
            return;
        }

        const horas = parseFloat(jornada.fHorasDiarias);

        if (isNaN(horas) || horas <= 0) {
            alert("Las horas diarias deben ser mayores que cero");
            return;
        }

        const valores = {
            sTipo: jornada.sTipo,
            sObservaciones: jornada.sObservaciones,
            fHorasDiarias: horas,
            oferta_empleo_id: parseInt(jornada.oferta_empleo_id)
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
            '#jornadaModal [data-bs-dismiss="modal"]'
        );

        if (closeBtn) closeBtn.click();

        this.resetForm();
        await this.getAllJornadas();

        alert("Jornada guardada correctamente");
    }

    resetForm() {
        this.state.jornada = {
            sTipo: "",
            sObservaciones: "",
            fHorasDiarias: 0,
            oferta_empleo_id: false
        };

        this.state.activeId = false;
        this.state.isEdit = false;
    }

    async deleteJornada(jornada) {
        if (!confirm("¿Estás seguro de que quieres eliminar esta jornada?")) {
            return;
        }

        await this.orm.unlink(this.model, [jornada.id]);
        await this.getAllJornadas();
    }

    async searchJornadas() {
        const text = this.searchInput.el.value;

        this.state.jornadaList = await this.orm.searchRead(
            this.model,
            [
                '|',
                ['name', 'ilike', text],
                ['oferta_empleo_id.name', 'ilike', text]
            ],
            [
                "name",
                "sTipo",
                "sObservaciones",
                "fHorasDiarias",
                "oferta_empleo_id"
            ]
        );
    }
}

JornadasComponent.template = 'rrhh_upo.JornadasComponent';

registry.category('actions').add(
    'rrhh_upo.action_JornadasComponent',
    JornadasComponent
);
