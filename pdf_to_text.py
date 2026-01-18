import sys
import pymupdf
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'c:\Program Files\Tesseract-OCR\tesseract.exe'


def pdf_to_iast(input_pdf, page_number, output_txt):
    doc = pymupdf.open(input_pdf)
    page = doc[page_number - 1]
    pix = page.get_pixmap()
    image_filename = f'page-{page_number}.png'
    pix.save(image_filename)
    with open(output_txt, 'w', encoding='utf-8') as f:
        f.write(pytesseract.image_to_string(image_filename, lang='tam+san'))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python pdf_to_iast.py <input_pdf> <page_number> <output_txt>")
        sys.exit(1)

    input_pdf = sys.argv[1]
    page_number = int(sys.argv[2])
    output_txt = sys.argv[3]

    pdf_to_iast(input_pdf, page_number, output_txt)
