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

La interfaz y los archivos de BloomInstall son independientes del motor. Usar únicamente un método de instalación autorizado y una dependencia con permiso explícito para su uso y redistribución, si se empaqueta. La [nota MIT](https://github.com/FrizzleM/siboot/blob/main/ashell/THIRD_PARTY_NOTICES.md) identifica componentes de BariStore; no cubre por sí sola todo siboot. Si colabora FrizzleM, conservar los avisos originales y el crédito visible «Funciona con siboot de FrizzleM». No incorporar una copia de siboot ni un flujo de firma hasta resolver alcance, autorización y licencia.

## Criterio para publicarlo

Probar de principio a fin en un iPhone sin configuración previa. Registrar: apertura desde Safari, llegada a la ficha correcta, cancelación sin cambios, instalación confirmada, paquete visible y capaz de abrirse en iOS. Mientras no pase, no describir el botón como instalador en un toque.
