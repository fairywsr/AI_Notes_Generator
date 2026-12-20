import pymupdf

def read_pdf(file_path):
    doc = pymupdf.open(file_path)

    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text
