import pdfplumber

class PDFReader:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def extract_text_from_pdf(self) -> str:
        pdf_text = ""
        print('Inside PDF Reader')
        with pdfplumber.open(self.pdf_path) as pdf:
            for page in pdf.pages:
                pdf_text += page.extract_text()
        return pdf_text