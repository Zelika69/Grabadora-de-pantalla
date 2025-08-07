# Grabadora de Pantalla Premium

Una aplicación moderna de grabación de pantalla con interfaz profesional inspirada en Kaspersky Premium.

## Características

- 🎥 **Grabación en alta calidad**: Captura tu pantalla en formato MP4
- 🎨 **Interfaz moderna**: Diseño oscuro con acentos verde neón
- 📁 **Gestión de archivos**: Organización automática de grabaciones
- ⚡ **Fácil de usar**: Interfaz intuitiva con botones grandes
- 🔒 **Diseño profesional**: Inspirado en herramientas de seguridad premium

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/tu-usuario/grabadora-pantalla-premium.git
cd grabadora-pantalla-premium
```

2. Crea un entorno virtual:
```bash
python -m venv venv
```

3. Activa el entorno virtual:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Instala las dependencias:
```bash
pip install opencv-python pyautogui numpy
```

## Uso

Ejecuta la aplicación:
```bash
python screen_recorder_gui.py
```

### Funciones principales:

- **🎥 Grabar ahora**: Inicia la grabación de pantalla
- **⏹️ Detener**: Detiene la grabación actual
- **📁 Ver Historial**: Abre la carpeta con las grabaciones guardadas

## Estructura del proyecto

```
grabadora/
├── screen_recorder_gui.py    # Aplicación principal con GUI
├── screen_recorder.py        # Módulo de grabación básico
├── recordings/              # Carpeta de grabaciones (excluida de Git)
├── venv/                    # Entorno virtual (excluido de Git)
├── .gitignore              # Archivos ignorados por Git
└── README.md               # Este archivo
```

## Requisitos del sistema

- Python 3.7+
- OpenCV
- PyAutoGUI
- NumPy
- Tkinter (incluido con Python)

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -am 'Añadir nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Capturas de pantalla

### Interfaz principal
La aplicación cuenta con una interfaz moderna y profesional con:
- Sidebar de navegación con iconos
- Botones con efectos hover
- Diseño oscuro con acentos verde neón
- Tipografía limpia y moderna

---

**Desarrollado con ❤️ para una experiencia de grabación profesional**