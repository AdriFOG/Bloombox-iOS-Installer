# BloomBox · Primera instalación web

Prototipo independiente en una rama de trabajo. Abrir index.html en un servidor HTTPS o en localhost. La página presenta únicamente BloomBox 4.2.0. El enlace conduce al activo oficial. Tras elegir una IPA en Archivos, el botón de confirmación compara el tamaño y el SHA-256 con los valores del [verificador original](../bloominstall/bloominstall.py). El navegador lee hasta 70.602.261 bytes de contenido de archivo en memoria para Web Crypto. No hay servidor de carga, analítica, solicitud de cuenta ni almacenamiento de archivos de emparejamiento. Cambiar de archivo invalida cualquier resultado anterior.

## Investigación

La documentación pública de siboot para a-Shell describe una primera ejecución con otra app de terminal, VPN local, red local, modo de desarrollo, emparejamiento y firma con la cuenta del usuario. El menú y la interfaz web forman parte de esa aplicación anfitriona. Una página que muestra BloomBox puede sustituir el menú, pero ese cambio no otorga privilegios de instalación a Safari. Se consultó la documentación sin reutilizar ni ejecutar código de siboot. [Guía de a-Shell](https://github.com/FrizzleM/siboot/blob/main/ashell/README.md).

Apple documenta distribución web directa en la UE para organizaciones autorizadas, aplicaciones notarizadas, usuarios elegibles y dominios registrados en App Store Connect. El sistema conserva sus pantallas de autorización. Estas condiciones también se tienen que verificar para la aplicación completa y sus capacidades. La IPA fijada por el verificador es la compilación sin firmar. En el material revisado no hay un paquete de distribución web emitido por Apple para BloomBox ni constancia de dominio autorizado. [Distribución web de Apple](https://developer.apple.com/support/web-distribution-eu/).

La distribución empresarial por web se limita a apps internas de una organización con el aprovisionamiento correspondiente. No proporciona una vía de distribución pública para este activo. [Distribución interna](https://support.apple.com/guide/deployment/depce7cefc4d/web).

## Pruebas

Con Python, Playwright para Python y su Chromium instalados (o la variable CHROMIUM_PATH apuntando a Chromium), ejecutar desde la raíz del repositorio:

```sh
python3 prototypes/first-install/tests/test_web.py /ruta/BloomBox-SideStore-unsigned.ipa
```

La prueba sirve esta carpeta en localhost, valida los datos contra el verificador Python y usa el selector y botón de la página. Para repetir en iPhone, servir esta misma carpeta en un entorno privado HTTPS, abrirla en Safari y probar el archivo oficial y uno alterado. Quedan pendientes la prueba de Safari físico y, si se acredita una distribución válida, la confirmación de iOS, aparición en Inicio y apertura funcional.
