# 🛒 Tienda Online — E-Commerce con Django

Aplicación web de comercio electrónico desarrollada con **Django** y **PostgreSQL**. Permite a los usuarios registrarse, explorar productos, agregar artículos al carrito y realizar pedidos.
Este proyecto fue creado con fines de aprendizaje y demostración de habilidades Full Stack utilizando el ecosistema Django.

---

## ✨ Características

- Registro e inicio de sesión de usuarios (`accounts`)
- Catálogo de productos con listado y detalle (`products`)
- Carrito de compras dinámico (`cart`)
- Interfaz responsiva con Bootstrap 5

---

## 🛠 Tecnologías

| Capa | Tecnología |
|---|---|
| Backend | Django 6.0.3 |
| Base de datos | PostgreSQL (psycopg2-binary 2.9.11) |
| Frontend | HTML + Bootstrap 5 (django-bootstrap5 26.2) |
| Iconos | django-bootstrap-icons 0.9.0 |
| Servidor ASGI | asgiref 3.11.1 |

---

## 📁 Estructura del proyecto

```
tienda_online/
├── accounts/        # Autenticación y perfil de usuario
├── cart/            # Lógica del carrito de compras
├── config/          # Configuración principal del proyecto (settings, urls, wsgi)
├── orders/          # Gestión de pedidos
├── products/        # Catálogo de productos
├── templates/       # Plantillas HTML globales
├── manage.py
└── requirements.txt
```

---

## ✅ Requisitos previos

- Python 3.12+
- PostgreSQL 14+
- pip

---

## 🚀 Instalación

1. **Clona el repositorio:**

   ```bash
   git clone https://github.com/GerardoEgR/tienda_online.git
   cd tienda_online
   ```

2. **Crea y activa un entorno virtual:**

   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux / macOS
   venv\Scripts\activate           # Windows
   ```

3. **Instala las dependencias:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Aplica las migraciones:**

   ```bash
   python manage.py migrate
   ```

5. **Crea un superusuario (opcional):**

   ```bash
   python manage.py createsuperuser
   ```

6. **Inicia el servidor de desarrollo:**

   ```bash
   python manage.py runserver
   ```

   La aplicación estará disponible en `http://127.0.0.1:8000/`.

---

## ⚙️ Configuración

Crea un archivo `.env` en la raíz del proyecto (o edita `config/settings.py`) con las siguientes variables:

```env
SECRET_KEY=tu_clave_secreta_aqui
DEBUG=True

DB_NAME=tienda_online_db
DB_USER=postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
```

> **Nota:** Asegúrate de que la base de datos exista en PostgreSQL antes de ejecutar las migraciones:
> ```sql
> CREATE DATABASE tienda_online_db;
> ```

---

## 🖥 Uso

| URL | Descripción |
|---|---|
| `/` | Página principal / listado de productos |
| `/accounts/register/` | Registro de nuevo usuario |
| `/accounts/login/` | Inicio de sesión |
| `/cart/` | Carrito de compras |
| `/admin/` | Panel de administración de Django |

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

> Desarrollado por [GerardoEgR](https://github.com/GerardoEgR)
