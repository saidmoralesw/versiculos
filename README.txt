---

# 📖 Juego Bíblico de Versículos

## ✨ Descripción

Aplicación web desarrollada en **Python (Django)** que permite practicar y aprender versículos bíblicos mediante dinámicas de juego.
El sistema valida respuestas, muestra retroalimentación visual con colores y guarda el progreso del usuario mediante un login.

## 🎮 Características

* Validación de versículos con colores:

  * ✅ Verde: respuesta correcta.
  * ❌ Naranja: respuesta incorrecta.
  * 🔵 Azul: respuesta correcta en racha de 3 aciertos.
* Sistema de **puntos y rachas** con bonificaciones.
* **Login y registro** para guardar puntuaciones y estadísticas.
* **Niveles de dificultad**: fácil, medio y difícil.
* **Estadísticas personales**: puntuación total, racha más larga, versículos más fallados.
* Modo **práctica** y modo **juego** (con límite de tiempo).

## 🛠️ Tecnologías utilizadas

* **Backend:** Django (Python).
* **Frontend:** HTML + CSS (con opción de Bootstrap o Tailwind).
* **Base de datos:** SQLite.

## 🚀 Instalación y uso

1. Clona este repositorio:

   ```bash
   --git clone https://github.com/tuusuario/juego-biblico.git
   cd juego-biblico
   ```
2. Crea y activa un entorno virtual:

   ```bash
   python -m venv env
   source env/bin/activate   # en Linux/Mac
   env\Scripts\activate      # en Windows
   ```
3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```
4. Aplica migraciones:

   ```bash
   python manage.py migrate
   ```
5. Ejecuta el servidor:

   ```bash
   python manage.py runserver
   ```
6. Abre en tu navegador:

   ```
   http://127.0.0.1:8000/
   ```

## 📊 Futuras mejoras

* Ranking global entre usuarios.
* API REST para uso en aplicaciones móviles.
* PWA para jugar offline.
* Sistema de logros más visual con animaciones.

## 🙌 Autor

Proyecto desarrollado por Said Morales , con el propósito de aprender Django y compartir una forma divertida de estudiar la Biblia.

---