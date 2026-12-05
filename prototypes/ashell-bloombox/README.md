# Prototipo: BloomBox preseleccionado en siboot

Este directorio vive en el repo del instalador. No contiene ni distribuye siboot modificado, no pide credenciales y no instala nada. `index.html` es una maqueta funcional del paso de selección; copia el enlace oficial como respaldo. La guía pública y el flujo de MediaBloom quedan sin cambios.

## Ruta propuesta, no implementada en siboot

1. **Instalación de BloomBox** abre, por decisión del usuario, un atajo guardado en el iPhone, si Safari y a‑Shell mini permiten el salto. El atajo debe ejecutar una acción fija, no un comando que venga como parámetro de la página.
2. El modo `siboot bloombox` (nombre propuesto; no existe en la versión pública actual) abre un panel con una sola opción, **BloomBox**. No acepta URL, comando, nombre de archivo, ni otros parámetros provenientes de Safari. La fuente autorizada y la identidad del paquete se fijan en la integración, y el binario se verifica antes de enviarlo al instalador existente.
3. El botón **Instalar BloomBox** inicia el flujo existente de siboot. No se descarga ni se firma al abrir el enlace. Se mantienen la autorización del usuario, el emparejamiento, la firma y los mensajes de error de iOS.
4. Si no existe el atajo, el salto no abre o siboot no está preparado, mostrar **Copiar enlace oficial** y los pasos probados en a‑Shell mini. Las credenciales no pasan por BloomBox Installer ni por parámetros del atajo.

## Contrato de prueba

- Paquete de prueba: [BloomBox 4.2.0](https://github.com/AdriFOG/Bloombox-iOS/releases/download/v4.2.0/BloomBox-SideStore-unsigned.ipa); publicado como estable.
- Huella publicada: `sha256:4b00a5dae2eeb10c842b74bb925ae779f375b697b48ee55f60fb304c9b1ddfab`.
- No alterar el catálogo ni la actualización de siboot en el modo normal.
- Probar en iOS 27: instalación limpia (sin hacerla sobre datos de producción), atajo ausente, Safari y navegador de Facebook, límite de firma, cancelación antes de instalar y reinicio después de emparejar.
- No activar la entrada para el público hasta confirmar los pasos en iPhone y disponer de un modo oficial en siboot.

## Referencias

- [CLI de siboot en la revisión inspeccionada](https://github.com/FrizzleM/siboot/blob/8ef2e212193fe3d20e79e58c0f7a73be93ce2b32/ashell/siboot/main.py): no acepta una opción de instalación preseleccionada.
- [Documentación de Atajos de Apple](https://support.apple.com/guide/shortcuts/apd624386f42/ios): un enlace puede ejecutar un atajo **ya guardado**, no crearlo.
