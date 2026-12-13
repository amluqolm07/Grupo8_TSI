/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class GestorSolicitudes extends Component {
    setup() {
        this.state = useState({
            solicitud: { concepto: "" },
            solicitudes: [],
            filtro: "todas",
            isEdit: false,
            activeId: false,
            error: "",
        })
        this.orm = useService("orm")
        this.model = "rrhh_upo.solicitud"
        this.searchInput = useRef("search-input")

        onWillStart(async () => {
            await this.cargarSolicitudes()
        })
    }

    async cargarSolicitudes() {
        const dominio = []
        const texto = this.searchInput.el ? this.searchInput.el.value : ""
        if (texto) {
            dominio.push(["concepto", "ilike", texto])
        }
        if (this.state.filtro !== "todas") {
            dominio.push(["estado", "=", this.state.filtro])
        }
        this.state.solicitudes = await this.orm.searchRead(this.model, dominio, ["name", "concepto", "estado"])
    }

    async cambiarFiltro(filtro) {
        this.state.filtro = filtro
        await this.cargarSolicitudes()
    }

    nuevaSolicitud() {
        this.resetForm()
        this.state.isEdit = false
        this.state.activeId = false
    }

    editarSolicitud(solicitud) {
        this.state.error = ""
        this.state.isEdit = true
        this.state.activeId = solicitud.id
        this.state.solicitud = { concepto: solicitud.concepto || "" }
    }

    async guardarSolicitud() {
        if (this.state.solicitud.concepto.length < 10) {
            this.state.error = "El concepto debe tener al menos 10 caracteres."
            return
        }

        if (!this.state.isEdit) {
            await this.orm.create(this.model, [this.state.solicitud])
        } else {
            await this.orm.write(this.model, [this.state.activeId], this.state.solicitud)
        }

        const closeBtn = document.querySelector('#solicitudModal [data-bs-dismiss="modal"]')
        if (closeBtn) closeBtn.click()

        this.resetForm()
        await this.cargarSolicitudes()
    }

    async borrarSolicitud(solicitud) {
        if (!confirm("¿Seguro que quieres borrar esta solicitud?")) {
            return
        }
        await this.orm.unlink(this.model, [solicitud.id])
        await this.cargarSolicitudes()
    }

    async cambiarEstado(solicitud, estado) {
        await this.orm.write(this.model, [solicitud.id], { estado: estado })
        await this.cargarSolicitudes()
    }

    resetForm() {
        this.state.solicitud = { concepto: "" }
        this.state.error = ""
    }
}

GestorSolicitudes.template = 'rrhh_upo.GestorSolicitudes';
registry.category('actions').add('rrhh_upo.action_gestor_solicitudes', GestorSolicitudes);