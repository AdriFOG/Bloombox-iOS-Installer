"use strict";

const expectedBytes = 70602261;
const expectedSHA256 = "4b00a5dae2eeb10c842b74bb925ae779f375b697b48ee55f60fb304c9b1ddfab";
const picker = document.getElementById("ipa");
const confirmButton = document.getElementById("verify");
const statusText = document.getElementById("status");
let revision = 0;

function selectionChanged() {
    revision++;
    statusText.textContent = "";
    confirmButton.disabled = !picker.files.length;
}

picker.addEventListener("change", selectionChanged);
window.addEventListener("pageshow", selectionChanged);

confirmButton.addEventListener("click", async () => {
    const file = picker.files[0];
    if (!file || confirmButton.disabled) return;
    const current = ++revision;
    if (file.size !== expectedBytes) {
        statusText.textContent = "El tamaño difiere de la IPA oficial de BloomBox 4.2.0.";
        return;
    }
    if (!window.crypto?.subtle) {
        statusText.textContent = "La verificación requiere un navegador con SHA-256 en un contexto seguro.";
        return;
    }
    confirmButton.disabled = true;
    statusText.textContent = "Verificando el archivo local…";
    try {
        const bytes = await file.arrayBuffer();
        if (current !== revision) return;
        const digest = await crypto.subtle.digest("SHA-256", bytes);
        if (current !== revision) return;
        const hex = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, "0")).join("");
        statusText.textContent = hex === expectedSHA256
            ? "IPA oficial verificada. El archivo sigue sin firmar. BloomBox no se ha instalado."
            : "El SHA-256 difiere de la IPA oficial de BloomBox 4.2.0.";
    } catch {
        if (current === revision) statusText.textContent = "No se pudo leer o verificar el archivo. Vuelve a seleccionarlo.";
    } finally {
        if (current === revision) confirmButton.disabled = false;
    }
});
