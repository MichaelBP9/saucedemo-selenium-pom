# 🛒 Framework de Automatización End-to-End - SauceDemo E-Commerce

## 📝 Descripción del Proyecto
Este proyecto consiste en el diseño e implementación de un framework de pruebas automatizadas desde cero para una plataforma de comercio electrónico simulada (*SauceDemo*). 

El objetivo principal fue automatizar el **flujo crítico de negocio (Happy Path)**: desde el inicio de sesión del usuario, la selección y adición de productos al carrito, hasta la carga de datos de facturación y la confirmación exitosa de la compra (Checkout).

Para este desarrollo se aplicaron estándares de la industria como el patrón de diseño **Page Object Model (POM)**, garantizando que el código sea limpio, modular y fácil de mantener a largo plazo.

---

## 🛠️ Tecnologías y Herramientas Utilizadas
- **Lenguaje de Programación:** Python 3.13
- **Herramienta de Automatización:** Selenium WebDriver (v4.45.0)
- **Framework de Pruebas:** Pytest
- **Patrón de Diseño:** Page Object Model (POM)
- **Gestión de Drivers:** Webdriver-Manager (para garantizar la compatibilidad con Chrome)

---

## 🏗️ Arquitectura del Proyecto (POM)
La estructura del proyecto está dividida para separar los elementos de la interfaz de usuario de la lógica de las pruebas:

proyecto-automatizacion-qa/ │ ├── pages/ # Capa de Páginas (Locators & Actions) │ ├── login_page.py # Control de la pantalla de Login │ ├── inventory_page.py # Catálogo de productos y apertura del carrito │ └── cart_page.py # Flujo de checkout y confirmación │ ├── tests/ # Capa de Pruebas (Assertions) │ ├── conftest.py # Configuración del WebDriver (Fixtures, Incógnito, Setup/Teardown) │ └── test_checkout.py # Script del caso de prueba End-to-End │ ├── requirements.txt # Dependencias del proyecto └── README.md # Documentación del proyecto

---

## 🧪 Escenario Automatizado (Test Caso)
**Nombre:** `test_flujo_compra_exitoso`
1. **Precondición:** Abrir el navegador en la página de inicio.
2. Iniciar sesión con credenciales válidas (`standard_user`).
3. Validar el ingreso correcto a la pantalla de inventario.
4. Agregar un producto ("Sauce Labs Backpack") al carrito.
5. Validar que el contador del ícono del carrito se actualice a "1".
6. Navegar hacia la pantalla del carrito de compras.
7. Avanzar al Checkout e ingresar datos personales simulados.
8. Completar la orden y validar el mensaje de confirmación final en la URL.

---

## ⚙️ Desafíos Técnicos Resueltos (Criterio de QA)
Durante el desarrollo se identificaron y solucionaron incidencias críticas de entorno y sincronización:
- **Mitigación de Pop-ups del Navegador:** Se configuró Chrome en modo `--incognito` y se desactivaron mediante preferencias (`prefs`) los gestores de contraseñas nativos de Google para evitar que alertas de seguridad bloquearan físicamente los elementos interactivos del DOM (como el botón del carrito).
- **Control de Asincronía:** Se implementaron esperas explícitas (`WebDriverWait`) con condiciones esperadas (`EC`) para evitar fallos por milisegundos en la carga de elementos entre pantallas.
- **Evitación de Conflictos de Naming:** Se reestructuró el alcance de las variables y métodos en la capa `pages` para evitar la sobreescritura de tuplas de localización con funciones ejecutables.

---