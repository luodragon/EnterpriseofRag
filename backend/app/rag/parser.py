import pandas as pd
import os
from rapidocr_onnxruntime import RapidOCR
from pdf2image import convert_from_path
from docx import Document

def parse_docx(file_path):
    doc = Document(file_path)
    text = []
    for p in doc.paragraphs:
        text.append(p.text)

    return "\n".join(text)


def parse_excel(file_path):

    excel = pd.ExcelFile(file_path)

    result = []

    for sheet in excel.sheet_names:

        df = pd.read_excel(
            file_path,
            sheet_name=sheet
        )

        result.append(
            df.to_string(index=False)
        )

    return "\n".join(result)

def parse_pdf(file_path):
    images = convert_from_path(
        "../../../uploads/linux私房.pdf",
        first_page=1,
        last_page=1,
        dpi=150
    )
    images[0].save("page1.png")
    ocr = RapidOCR()
    result, _ = ocr("page1.png")
    for item in result:
        print(item[1])





def parse_file(file_path):

    ext = os.path.splitext(
        file_path
    )[1].lower()

    if ext == ".pdf":
        return parse_pdf(file_path)

    elif ext == ".docx":
        return parse_docx(file_path)

    elif ext in [".xls", ".xlsx"]:
        return parse_excel(file_path)

    else:
        raise Exception(
            "不支持的文件类型"
        )