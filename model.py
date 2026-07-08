import os


def convert_pdf_to_word(pdf_path, output_path=None, progress_callback=None):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"No se encuentra el archivo: {pdf_path}")

    if output_path is None:
        output_path = os.path.splitext(pdf_path)[0] + ".docx"

    try:
        _convert_with_pdf2docx(pdf_path, output_path, progress_callback)
        return output_path
    except ImportError:
        pass

    try:
        _convert_with_fitz(pdf_path, output_path, progress_callback)
        return output_path
    except ImportError:
        raise ImportError(
            "No hay librerias de conversion disponibles.\n"
            "Instala con: pip install pdf2docx\n"
            "O: pip install PyMuPDF python-docx"
        )


def _convert_with_pdf2docx(pdf_path, output_path, progress_callback=None):
    from pdf2docx import Converter
    cv = Converter(pdf_path)
    cv.convert(output_path, start=0, end=None)
    cv.close()


def _convert_with_fitz(pdf_path, output_path, progress_callback=None):
    import fitz
    from docx import Document
    from docx.shared import Inches
    from io import BytesIO

    doc = Document()
    pdf_document = fitz.open(pdf_path)
    total_pages = len(pdf_document)

    for page_num in range(total_pages):
        page = pdf_document[page_num]
        text = page.get_text()
        if text.strip():
            doc.add_heading(f"Pagina {page_num + 1}", level=2)
            for para in text.split('\n'):
                if para.strip():
                    doc.add_paragraph(para.strip())

        images = page.get_images(full=True)
        for img in images:
            base_image = pdf_document.extract_image(img[0])
            doc.add_picture(BytesIO(base_image["image"]), width=Inches(5))

        if progress_callback:
            progress_callback(page_num + 1, total_pages)

    pdf_document.close()
    doc.save(output_path)
