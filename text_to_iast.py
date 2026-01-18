import sys
from aksharamukha import transliterate

def convert_to_iast(text):
    return transliterate.process('autodetect', 'IAST', text)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python text_to_iast.py <file_with_utf8.txt> <output_iast.txt>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, 'r', encoding='utf-8') as f:
        text = f.read()
        iast_text = convert_to_iast(text)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(iast_text)
