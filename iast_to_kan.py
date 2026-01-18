import sys
from aksharamukha import transliterate

def convert_to_kan(text):
    return transliterate.process('IAST', 'Kannada', text)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python iast_to_kan.py <file_with_iast.txt> <output_kan.txt>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, 'r', encoding='utf-8') as f:
        text = f.read()
        kan_text = convert_to_kan(text)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(kan_text)
