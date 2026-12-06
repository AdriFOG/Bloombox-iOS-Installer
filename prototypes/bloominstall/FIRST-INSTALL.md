# BloomInstall: primera instalación de BloomBox

El prototipo `source.json` no es el instalador. El objetivo es comenzar en Safari en un iPhone que nunca haya tenido BloomBox ni siboot, y terminar con BloomBox en la pantalla de inicio.

## Alcance de la primera versión

- Una sola ficha: BloomBox estable. Nada de catálogos, configuración de fuentes ni pegar URLs de IPA.
- Mostrar qué herramienta se necesita y por qué antes de abrirla. El usuario inicia el proceso con un toque.
- Validar la procedencia y la suma SHA-256 de la IPA oficial. Una discrepancia debe impedir que se continúe.
- La confirmación y la autorización de iOS deben permanecer visibles. La web no recibe credenciales, certificados ni archivos de emparejamiento.
- No reemplazar una instalación existente durante una prueba sin avisar.
- Si el navegador interno de Facebook no abre la herramienta, mostrar «Abrir en Safari» sin perder las instrucciones.

## Motor

La implementación nueva es original, sin código ni dependencia de siboot. Siboot de FrizzleM queda como referencia conceptual, no como motor de esta versión. La página del prototipo anterior conserva su crédito porque sí abre el siboot original.

`bloominstall.py` ya comprueba la IPA estable oficial, por archivo local o por descarga opcional. No firma ni instala. La release disponible es una IPA sin firmar. Para instalar desde cero falta una build y un canal autorizados por iOS; no se intenta eludir esa exigencia. TestFlight es un candidato para una edición compatible, no un canal confirmado para la IPA actual.

## Criterio para publicarlo

Probar de principio a fin en un iPhone sin configuración previa. Registrar: apertura desde Safari, llegada a la ficha correcta, cancelación sin cambios, instalación confirmada, paquete visible y capaz de abrirse en iOS. Mientras no pase, no describir el botón como instalador en un toque.
