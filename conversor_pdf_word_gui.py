import sys
from view import GUIView
from controller import AppController


def main():
    try:
        view = GUIView()
    except NameError:
        print("Error: tkinter no esta instalado en este sistema.")
        print("Usa la version CLI: python conversor_pdf_word.py <archivo.pdf>")
        sys.exit(1)

    controller = AppController(view)
    controller.run()


if __name__ == "__main__":
    main()
