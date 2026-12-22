# Semana 2 — Fundamentos y diseño de pruebas automatizadas

**Unidad didáctica:** Testing y Automatización de Pruebas Funcionales · 2026-II  
**Indicador de logro:** C5.IL1. Describe técnicas de desarrollo de script en función del proceso formal de pruebas  
**Instrumento de evaluación:** Lista de cotejo (ver `lista-cotejo.md`)  
**Documento generado:** 2026-12-22 10:33:29 Hora est. Pacífico, Sudamérica · Fuente de resultados: ejecuciones reales (`evidence/`)

## 1. Criterio de aceptación (Gherkin)

- **Dado que** estoy en la página de login de TecnoShop
- **Cuando** ingreso usuario "standard_user" y clave "secret_sauce"
- **Entonces** veo la página de productos

## 2. Fundamentos: QA, QC y Testing

| Concepto | Enfoque | Objetivo | En este proyecto |
| --- | --- | --- | --- |
| **QA** (Quality Assurance) | Preventivo, orientado al proceso | Prevenir defectos mejorando los procesos de desarrollo y pruebas | Definición del criterio de aceptación, matriz de casos trazable y validación unitaria del diseño |
| **QC** (Quality Control) | Reactivo, orientado al producto | Detectar defectos en el producto construido | Ejecución real de los casos CP-01..CP-08 sobre TecnoShop y revisión de resultados |
| **Testing** | Ejecución del software | Encontrar fallas y verificar que el comportamiento coincide con lo esperado | Parte de QC: automatización con Selenium WebDriver 4 y evidencias por caso |

## 3. Tipos de pruebas y criterios de automatización

| Tipo | Alcance | Aplicación en la Semana 2 |
| --- | --- | --- |
| **Unitarias** | Método o clase aislada | `unitarias/` (JUnit 5): valida el Calificador (camino básico y límites) y la integridad del catálogo de casos |
| **Integración / API** | Módulos o servicios HTTP | `postman/API-Posts.postman_collection.json` (Postman + Newman): 8 peticiones sobre API pública JSONPlaceholder y API de TecnoShop |
| **Funcionales** | Flujo de usuario en la interfaz | `runners/run_semana2.py` (Selenium WebDriver 4 + Chrome headless) y `selenium/` (TestNG + POM): ejecutan CP-01..CP-08 sobre TecnoShop |

**¿Cuándo automatizar?** Conviene en pruebas repetitivas o de regresión: son más rápidas, repetibles y eliminan el error humano. No todo se automatiza: las pruebas exploratorias o de uso único se ejecutan manualmente. En esta semana el diseño de casos es la base para los scripts de las semanas 7–17.

## 4. Matriz de casos de prueba (entregable)

| ID | Descripción | Precondición | Pasos | Entrada / Datos | Resultado esperado | Prioridad | Resultado obtenido (real) | Estado | Evidencia |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CP-01 | Login válido: Inicio de sesión con credenciales válidas | Navegador abierto en /sut/ sin sesión activa. | 1. Ingresar "standard_user" en Username (id=user-name). 2. Ingresar "secret_sauce" en Password (id=password). 3. Hacer clic en Login (id=login-button). 4. Verificar el título de la página de productos. | standard_user / secret_sauce | Muestra "Products" | Alta | Título mostrado: "Products"; URL: http://127.0.0.1:8765/sut/productos | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-01.png) |
| CP-02 | Clave incorrecta: Rechazo de credenciales con clave inválida | Navegador abierto en /sut/ sin sesión activa. | 1. Ingresar "standard_user" en Username. 2. Ingresar "mala" en Password. 3. Hacer clic en Login. 4. Verificar el mensaje de error. | standard_user / mala | Error "do not match" | Alta | Mensaje: "Epic sadface: Username and password do not match any user in this service" | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-02.png) |
| CP-03 | Usuario bloqueado: Rechazo de acceso a un usuario bloqueado | Navegador abierto en /sut/ sin sesión activa. | 1. Ingresar "locked_out_user" en Username. 2. Ingresar "secret_sauce" en Password. 3. Hacer clic en Login. 4. Verificar el mensaje de error. | locked_out_user / secret_sauce | Error "locked out" | Alta | Mensaje: "Epic sadface: Sorry, this user has been locked out." | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-03.png) |
| CP-04 | Campos vacíos: Validación de campos obligatorios vacíos | Navegador abierto en /sut/ sin sesión activa. | 1. Dejar Username vacío. 2. Dejar Password vacío. 3. Hacer clic en Login. 4. Verificar el mensaje de validación. | vacío / vacío | Error "Username is required" | Media | Mensaje: "Epic sadface: Username is required" | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-04.png) |
| CP-05 | Agregar producto: Añadir la Laptop Pro 14 al carrito de compras | Sesión iniciada como standard_user en /sut/productos, carrito vacío. | 1. Hacer clic en Add to cart de Laptop Pro 14 (id=add-to-cart-laptop-pro). 2. Verificar el contador del carrito. | Clic en Add to cart de la laptop | Contador del carrito = 1 | Media | Contador del carrito = 1 | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-05.png) |
| CP-06 | Ordenar por precio: Ordenamiento ascendente de productos por precio | Sesión iniciada como standard_user en /sut/productos. | 1. Seleccionar "Price (low to high)" en el selector de ordenamiento (value=lohi). 2. Leer el primer precio de la lista de productos. | Opción "Price (low to high)" | Primer precio = $7.99 | Baja | Primer precio = $7.99; primeros 3: ['$7.99', '$25.50', '$49.90'] | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-06.png) |
| CP-07 | Quitar producto: Eliminar la Laptop Pro 14 del carrito de compras | Sesión iniciada como standard_user con Laptop Pro 14 agregada (contador = 1). | 1. Hacer clic en Remove de Laptop Pro 14 (id=remove-laptop-pro). 2. Verificar que no exista el contador del carrito. | Clic en Remove de la laptop | El contador desaparece | Baja | Contadores de carrito presentes: 0 | APROBADO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-07.png) |
| CP-08 | Compra completa: Flujo completo de checkout con la Laptop Pro 14 | Sesión iniciada como standard_user con Laptop Pro 14 en el carrito. | 1. Abrir el carrito (.shopping_cart_link) y hacer clic en Checkout (id=checkout). 2. Ingresar First Name, Last Name y Postal Code. 3. Hacer clic en Continue (id=continue) y luego en Finish (id=finish). 4. Verificar el mensaje de confirmación. | Laptop + datos de envío | Mensaje "Thank you for your order!" | Alta | Error durante la ejecución: TimeoutException: Message:  \| URL=http://127.0.0.1:8765/sut/checkout/resumen \| pantalla='TecnoShop Tienda de tecnología y servicio técnico · SUT propio Carrito 1 standard_user Salir Resumen del pedido Envío para Dalton Pinto · Código postal: 21001 Total: $799.00 TecnoShop · Proyecto de Testing y Automatizaci' | FALLIDO | [Captura](evidence/runs/20261222_102950_a553/screenshots/CP-08.png) |

## 5. Ficha detallada de cada caso

### CP-01 — Login válido

- **Descripción:** Inicio de sesión con credenciales válidas
- **Objetivo:** Verificar que un usuario válido accede al catálogo de productos tras autenticarse.
- **Precondición:** Navegador abierto en /sut/ sin sesión activa.
- **Procedimiento:**
  1. Ingresar "standard_user" en Username (id=user-name).
  2. Ingresar "secret_sauce" en Password (id=password).
  3. Hacer clic en Login (id=login-button).
  4. Verificar el título de la página de productos.
- **Datos utilizados:** standard_user / secret_sauce (usuario=standard_user, clave=secret_sauce)
- **Resultado esperado:** Muestra "Products"
- **Resultado obtenido:** Título mostrado: "Products"; URL: http://127.0.0.1:8765/sut/productos
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-01.png

### CP-02 — Clave incorrecta

- **Descripción:** Rechazo de credenciales con clave inválida
- **Objetivo:** Verificar que el sistema rechaza el acceso y muestra el mensaje de error cuando la clave no coincide.
- **Precondición:** Navegador abierto en /sut/ sin sesión activa.
- **Procedimiento:**
  1. Ingresar "standard_user" en Username.
  2. Ingresar "mala" en Password.
  3. Hacer clic en Login.
  4. Verificar el mensaje de error.
- **Datos utilizados:** standard_user / mala (usuario=standard_user, clave=mala)
- **Resultado esperado:** Error "do not match"
- **Resultado obtenido:** Mensaje: "Epic sadface: Username and password do not match any user in this service"
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-02.png

### CP-03 — Usuario bloqueado

- **Descripción:** Rechazo de acceso a un usuario bloqueado
- **Objetivo:** Verificar que un usuario bloqueado no puede iniciar sesión y recibe el mensaje correspondiente.
- **Precondición:** Navegador abierto en /sut/ sin sesión activa.
- **Procedimiento:**
  1. Ingresar "locked_out_user" en Username.
  2. Ingresar "secret_sauce" en Password.
  3. Hacer clic en Login.
  4. Verificar el mensaje de error.
- **Datos utilizados:** locked_out_user / secret_sauce (usuario=locked_out_user, clave=secret_sauce)
- **Resultado esperado:** Error "locked out"
- **Resultado obtenido:** Mensaje: "Epic sadface: Sorry, this user has been locked out."
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-03.png

### CP-04 — Campos vacíos

- **Descripción:** Validación de campos obligatorios vacíos
- **Objetivo:** Verificar que el formulario exige el usuario cuando se intenta iniciar sesión sin datos.
- **Precondición:** Navegador abierto en /sut/ sin sesión activa.
- **Procedimiento:**
  1. Dejar Username vacío.
  2. Dejar Password vacío.
  3. Hacer clic en Login.
  4. Verificar el mensaje de validación.
- **Datos utilizados:** vacío / vacío (usuario=, clave=)
- **Resultado esperado:** Error "Username is required"
- **Resultado obtenido:** Mensaje: "Epic sadface: Username is required"
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-04.png

### CP-05 — Agregar producto

- **Descripción:** Añadir la Laptop Pro 14 al carrito de compras
- **Objetivo:** Verificar que al agregar un producto el contador del carrito se incrementa a 1.
- **Precondición:** Sesión iniciada como standard_user en /sut/productos, carrito vacío.
- **Procedimiento:**
  1. Hacer clic en Add to cart de Laptop Pro 14 (id=add-to-cart-laptop-pro).
  2. Verificar el contador del carrito.
- **Datos utilizados:** Clic en Add to cart de la laptop (producto=Laptop Pro 14, precio=$799.00)
- **Resultado esperado:** Contador del carrito = 1
- **Resultado obtenido:** Contador del carrito = 1
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-05.png

### CP-06 — Ordenar por precio

- **Descripción:** Ordenamiento ascendente de productos por precio
- **Objetivo:** Verificar que la opción Price (low to high) ordena el catálogo mostrando el menor precio primero.
- **Precondición:** Sesión iniciada como standard_user en /sut/productos.
- **Procedimiento:**
  1. Seleccionar "Price (low to high)" en el selector de ordenamiento (value=lohi).
  2. Leer el primer precio de la lista de productos.
- **Datos utilizados:** Opción "Price (low to high)" (orden=lohi, primer_precio_esperado=$7.99)
- **Resultado esperado:** Primer precio = $7.99
- **Resultado obtenido:** Primer precio = $7.99; primeros 3: ['$7.99', '$25.50', '$49.90']
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-06.png

### CP-07 — Quitar producto

- **Descripción:** Eliminar la Laptop Pro 14 del carrito de compras
- **Objetivo:** Verificar que al quitar el único producto del carrito desaparece el contador.
- **Precondición:** Sesión iniciada como standard_user con Laptop Pro 14 agregada (contador = 1).
- **Procedimiento:**
  1. Hacer clic en Remove de Laptop Pro 14 (id=remove-laptop-pro).
  2. Verificar que no exista el contador del carrito.
- **Datos utilizados:** Clic en Remove de la laptop (producto=Laptop Pro 14)
- **Resultado esperado:** El contador desaparece
- **Resultado obtenido:** Contadores de carrito presentes: 0
- **Estado:** APROBADO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-07.png

### CP-08 — Compra completa

- **Descripción:** Flujo completo de checkout con la Laptop Pro 14
- **Objetivo:** Verificar que el flujo de compra finaliza correctamente al ingresar datos de envío válidos.
- **Precondición:** Sesión iniciada como standard_user con Laptop Pro 14 en el carrito.
- **Procedimiento:**
  1. Abrir el carrito (.shopping_cart_link) y hacer clic en Checkout (id=checkout).
  2. Ingresar First Name, Last Name y Postal Code.
  3. Hacer clic en Continue (id=continue) y luego en Finish (id=finish).
  4. Verificar el mensaje de confirmación.
- **Datos utilizados:** Laptop + datos de envío (producto=Laptop Pro 14, first_name=Dalton, last_name=Pinto, postal_code=21001)
- **Resultado esperado:** Mensaje "Thank you for your order!"
- **Resultado obtenido:** Error durante la ejecución: TimeoutException: Message:  | URL=http://127.0.0.1:8765/sut/checkout/resumen | pantalla='TecnoShop Tienda de tecnología y servicio técnico · SUT propio Carrito 1 standard_user Salir Resumen del pedido Envío para Dalton Pinto · Código postal: 21001 Total: $799.00 TecnoShop · Proyecto de Testing y Automatizaci'
- **Estado:** FALLIDO
- **Evidencia verificable:** evidence/runs/20261222_102950_a553/screenshots/CP-08.png

## 6. Resumen de ejecución real

- Casos con resultado registrado: **8** de 8
- Aprobados: **7** · Fallidos: **1**
- Los resultados se actualizan automáticamente al ejecutar pruebas desde la aplicación web (`python server.py`) o directamente (`python runners/run_semana2.py`).
- Historial completo, registros de consola y capturas: carpeta `evidence/`.
