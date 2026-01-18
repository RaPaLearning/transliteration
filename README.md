# PDF transliteration tool for Tamil and Sanskrit Text

A Python-based OCR (Optical Character Recognition) tool that extracts text from PDF files containing scanned pages with Tamil and Sanskrit text.

## Example usage

1. `python pdf_to_text.py thirupalliyeluchi_vyagyanangal.pdf 3 eluchi-3.txt`
1. `python text_to_iast.py eluchi-3.txt eluchi-3-iast.txt`
1. `python iast_to_kan.py eluchi-3-iast.txt eluchi-3-kan.txt`

## Try outs

Tesseract command line

"c:\Program Files\Tesseract-OCR\tesseract.exe" -l tam+san page-0.png out

## Prerequisites

### Install OCR Engine

Tesseract OCR Engine

- **Windows**: Download from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
- **Linux**: `sudo apt-get install tesseract-ocr tesseract-ocr-san`
- **macOS**: `brew install tesseract tesseract-lang`

### Language Data

Get the language data files

- Download `san.traineddata` and `tam.traineddata` from [tessdata repository](https://github.com/tesseract-ocr/tessdata)
- Place it in your Tesseract tessdata directory

## Installation

Install Python dependencies

```bash
pip install -r requirements.txt
```
