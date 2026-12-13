/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class HistorialLaboralOwl extends Component {
    setup() {
        this.state = useState({
            registro: { name: "", fSueldo: 1000.0 },
            registroList: [],
            isEdit: false,
            activeId: false,
        });
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.model = "rrhh_upo.historial_laboral";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllRegistros();
        });
    }

    async getAllRegistros() {
        this.state.registroList = await this.orm.searchRead(
            this.model,
            [],
            ["name", "fSueldo"]
        );
    }

    addRegistro() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    editRegistro(registro) {
        this.state.activeId = registro.id;
        this.state.isEdit = true;
        this.state.registro = {
            id: registro.id,
            name: registro.name,
            fSueldo: registro.fSueldo,
        };
    }

    async saveRegistro() {
        const sueldo = parseFloat(this.state.registro.fSueldo);
        if (!this.state.registro.name || !this.state.registro.name.trim()) {
            this.notification.add("El ID es obligatorio", { type: "warning" });
            return;
        }
        if (isNaN(sueldo) || sueldo <= 0) {
            this.notification.add("El sueldo debe ser mayor que cero", { type: "warning" });
            return;
        }

        const payload = {
            name: this.state.registro.name.trim().slice(0, 7),
            fSueldo: sueldo,
        };

        if (!this.state.isEdit) {
            await this.orm.create(this.model, [payload]);
            this.notification.add("Registro creado correctamente", { type: "success" });
        } else {
            await this.orm.write(this.model, [this.state.activeId], payload);
            this.notification.add("Registro actualizado correctamente", { type: "success" });
        }

        const closeBtn = document.querySelector('#historialModal [data-bs-dismiss="modal"]');
        if (closeBtn) closeBtn.click();
        this.resetForm();
        await this.getAllRegistros();
    }

    resetForm() {
        this.state.registro = { name: "", fSueldo: 1000.0 };
    }

    async deleteRegistro(registro) {
        await this.orm.unlink(this.model, [registro.id]);
        this.notification.add("Registro eliminado", { type: "info" });
        await this.getAllRegistros();
    }

    async searchRegistros() {
        const text = this.searchInput.el ? this.searchInput.el.value : "";
        const domain = text ? [['name', 'ilike', text]] : [];
        this.state.registroList = await this.orm.searchRead(
            this.model,
            domain,
            ["name", "fSueldo"]
        );
    }

    async updateSueldo(e, registro) {
        const nuevoSueldo = parseFloat(e.target.value);
        if (isNaN(nuevoSueldo) || nuevoSueldo <= 0) {
            this.notification.add("El sueldo debe ser mayor que cero", { type: "warning" });
            await this.getAllRegistros();
            return;
        }
        await this.orm.write(this.model, [registro.id], { fSueldo: nuevoSueldo });
        this.notification.add("Sueldo actualizado", { type: "success" });
        await this.getAllRegistros();
    }
}

HistorialLaboralOwl.template = 'rrhh_upo.HistorialLaboralOwl';
registry.category('actions').add('rrhh_upo.action_HistorialLaboralOwl_js', HistorialLaboralOwl);