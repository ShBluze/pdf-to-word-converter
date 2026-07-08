import sys
from view import CLIView
from controller import AppController


def main():
    view = CLIView()
    args = view.get_args()
    try:
        from model import convert_pdf_to_word
        output = convert_pdf_to_word(args.pdf, args.output)
        view.show_info(f"¡Completado! Archivo guardado en: {output}")
    except Exception as e:
        view.show_error(str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
