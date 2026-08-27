"""
BioBoard — lanzador de escritorio
---------------------------------
Abre BioBoard.html dentro de una ventana nativa de Windows (usa el motor
Edge WebView2 que ya viene instalado en Windows 10/11), en vez de un
navegador con pestañas y barra de direcciones. Pensado para convertirse
en un .exe con PyInstaller y correr directo en la pizarra IdeaHub.

INSTALAR DEPENDENCIAS (una sola vez):
    pip install pywebview pythonnet

PROBAR SIN EMPAQUETAR:
    python app.py

CONVERTIR A .EXE (ver build.bat, o a mano):
    pip install pyinstaller
    pyinstaller --onefile --windowed --name BioBoard --add-data "BioBoard.html;." app.py

El .exe queda en la carpeta dist/BioBoard.exe
"""

"""
BioBoard — lanzador de escritorio
---------------------------------
Abre BioBoard.html dentro de una ventana nativa de Windows (usa el motor
Edge WebView2 que ya viene instalado en Windows 10/11), en vez de un
navegador con pestañas y barra de direcciones. Pensado para convertirse
en un .exe con PyInstaller y correr directo en la pizarra IdeaHub.

También permite usar "Abrir con" desde un PDF en el explorador de Windows:
cuando Windows abre BioBoard.exe pasándole la ruta del PDF como argumento,
este script la lee y se la entrega a la página web para que la cargue
automáticamente al arrancar.

INSTALAR DEPENDENCIAS (una sola vez):
    pip install pywebview pythonnet

PROBAR SIN EMPAQUETAR:
    python app.py
    python app.py "C:\\ruta\\a\\un\\documento.pdf"

CONVERTIR A .EXE (ver build.bat, o a mano):
    pip install pyinstaller
    pyinstaller --onefile --windowed --name BioBoard --add-data "BioBoard.html;." app.py

El .exe queda en la carpeta dist/BioBoard.exe
"""

import os
import sys
import base64
import webview


def resource_path(relative_path):
    """Devuelve la ruta absoluta al archivo, tanto si se corre como script
    normal (python app.py) como si ya está empaquetado dentro de un .exe
    hecho con PyInstaller."""
    try:
        base_path = sys._MEIPASS  # carpeta temporal que usa PyInstaller
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


class Api:
    """Puente Python <-> JavaScript. BioBoard.html llama a
    window.pywebview.api.get_initial_pdf() apenas arranca, para saber si
    Windows le pidió abrir un PDF en particular (por ejemplo, con "Abrir
    con")."""

    def __init__(self, initial_file_path):
        self.initial_file_path = initial_file_path

    def get_initial_pdf(self):
        path = self.initial_file_path
        if not path:
            return None
        if not os.path.exists(path):
            return {"error": f"No se encontró el archivo: {path}"}
        try:
            with open(path, "rb") as f:
                data = f.read()
            return {
                "name": os.path.basename(path),
                "base64": base64.b64encode(data).decode("ascii"),
            }
        except Exception as e:
            return {"error": str(e)}


def get_file_arg():
    """El primer argumento de línea de comandos es la ruta del PDF cuando
    Windows abre BioBoard.exe vía "Abrir con". Se ignoran banderas tipo
    --algo que PyInstaller/pywebview pudieran añadir."""
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            return arg
    return None


def main():
    html_path = resource_path("BioBoard.html")

    if not os.path.exists(html_path):
        raise FileNotFoundError(
            f"No se encontró BioBoard.html en:\n{html_path}\n"
            "Asegúrate de que app.py y BioBoard.html estén en la misma carpeta."
        )

    api = Api(get_file_arg())

    webview.create_window(
        "BioBoard",
        html_path,
        width=1366,
        height=768,
        maximized=True,   # abre a pantalla completa, ideal para la IdeaHub
        min_size=(900, 600),
        confirm_close=False,
        text_select=False,
        js_api=api,
    )

    # gui='edgechromium' fuerza el motor WebView2 en Windows (el mismo que
    # usa Edge). Si algo falla, pywebview cae automáticamente a otro motor
    # disponible en el sistema.
    webview.start(gui="edgechromium")


if __name__ == "__main__":
    main()

