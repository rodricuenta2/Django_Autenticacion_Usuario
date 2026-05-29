# Django Autenticación de Usuarios

Sistema de autenticación de usuarios desarrollado con **Django 6.0**, que incluye registro, inicio de sesión, cierre de sesión y vistas protegidas.

---

## Requisitos

- Python 3.10+
- pip

## Pasos para ejecutar el proyecto

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd Django_Autenticacion_Usuario
```

### 2. Crear y activar el entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar migraciones

```bash
python manage.py migrate
```

### 5. (Opcional) Crear un superusuario

```bash
python manage.py createsuperuser
```

### 6. Iniciar el servidor

```bash
python manage.py runserver
```

Visitar `http://127.0.0.1:8000/`

---

## Rutas principales

| Ruta | Nombre | Descripción | Requiere autenticación |
|------|--------|-------------|----------------------|
| `/` | `home` | Página de inicio | No |
| `/login/` | `login` | Inicio de sesión | No |
| `/register/` | `register` | Registro de usuario | No |
| `/logout/` | `logout` | Cierre de sesión | Sí (botón) |
| `/profile/` | `profile` | Panel de usuario (vista protegida) | **Sí** |
| `/admin/` | `admin` | Panel de administración Django | **Sí** |

---

## Usuario de prueba

Puedes crear un usuario manualmente:

```bash
python manage.py createsuperuser
```

O registrar un nuevo usuario desde la interfaz web en `/register/`.

---

## Estructura del proyecto

```
Django_Autenticacion_Usuario/
├── .venv/                          # Entorno virtual
├── autenticacion/                  # Configuración del proyecto Django
│   ├── settings.py
│   ├── urls.py                     # Rutas principales (incluye las de usuarios)
│   └── wsgi.py
├── usuarios/                       # App de autenticación
│   ├── templates/usuarios/
│   │   ├── base.html               # Template base (Bootstrap 5 + navbar + footer)
│   │   ├── home.html               # Página de inicio
│   │   ├── login.html              # Formulario de inicio de sesión
│   │   ├── register.html           # Formulario de registro
│   │   └── profile.html            # Panel de usuario (vista protegida)
│   ├── forms.py                    # Formulario de registro (RegisterForm)
│   ├── urls.py                     # Rutas de la app usuarios
│   └── views.py                    # Vistas (home, login, register, profile)
├── manage.py
├── requirements.txt                # Dependencias del proyecto
└── README.md
```

---

## Tutorial paso a paso (desde cero)

### 1. Crear el entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar Django

```bash
pip install django==6.0.5
pip freeze > requirements.txt
```

### 3. Crear el proyecto

```bash
django-admin startproject autenticacion .
```

### 4. Crear la app usuarios

```bash
python manage.py startapp usuarios
```

### 5. Configurar `autenticacion/settings.py`

Agregar `usuarios` a `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    "usuarios",
]
```

Configurar directorio de templates:

```python
TEMPLATES = [
    {
        ...
        "DIRS": [BASE_DIR / "templates"],
        ...
    },
]
```

Agregar redirecciones de autenticación:

```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "profile"
LOGOUT_REDIRECT_URL = "home"
```

### 6. Crear el formulario de registro (`usuarios/forms.py`)

```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={"class": "form-control"}))

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.setdefault("class", "form-control")
```

### 7. Crear las vistas (`usuarios/views.py`)

```python
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import RegisterForm

def home_view(request):
    return render(request, "usuarios/home.html")

class CustomLoginView(LoginView):
    template_name = "usuarios/login.html"

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "usuarios/register.html", {"form": form})

@login_required
def profile_view(request):
    return render(request, "usuarios/profile.html", {"user": request.user})
```

### 8. Configurar las URLs

**`usuarios/urls.py`**:

```python
from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", views.register_view, name="register"),
    path("profile/", views.profile_view, name="profile"),
]
```

**`autenticacion/urls.py`**:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("usuarios.urls")),
]
```

### 9. Crear los templates HTML con Bootstrap 5

Crear la carpeta `usuarios/templates/usuarios/` y los siguientes archivos:

- **`base.html`** — Template base con navbar (enlaces condicionales según autenticación), bloque de contenido y footer.
- **`home.html`** — Página de inicio con bienvenida y enlaces a login/register o perfil.
- **`login.html`** — Formulario de inicio de sesión.
- **`register.html`** — Formulario de registro.
- **`profile.html`** — Panel de usuario protegido con `@login_required`.

### 10. Ejecutar migraciones

```bash
python manage.py migrate
```

### 11. Iniciar el servidor

```bash
python manage.py runserver
```

### 12. Probar la aplicación

1. Visitar `http://127.0.0.1:8000/` → Página de inicio
2. Hacer clic en **Registrarse** → Crear un nuevo usuario
3. Iniciar sesión con las credenciales creadas
4. Acceder a **Mi Perfil** (vista protegida)
5. Cerrar sesión
6. Intentar acceder a `/profile/` directamente → Redirige al login

---

## Funcionalidades implementadas

- [x] Inicio de sesión con formulario
- [x] Cierre de sesión
- [x] Registro de nuevos usuarios
- [x] Vista protegida (panel de usuario) con `@login_required`
- [x] Redirección al login si no está autenticado
- [x] Template base con herencia de templates
- [x] Barra de navegación condicional (login/logout según estado)
- [x] Footer con año dinámico
- [x] Diseño responsivo con Bootstrap 5

---

## Capturas de evidencia

### Registro de usuario

<!-- Insertar captura de /register/ con el formulario de registro -->

### Inicio de sesión

<!-- Insertar captura de /login/ con el formulario de inicio de sesión -->

### Acceso a vista protegida

<!-- Insertar captura de /profile/ mostrando el panel de usuario autenticado -->

---

## Licencia

Proyecto educativo — Módulo 6: Desarrollo de Aplicaciones Web con Python Django.
