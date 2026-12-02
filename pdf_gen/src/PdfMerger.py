from enum import Enum
import fitz
class PaperSize():
    def __init__(self,width,height):
        self._width = width
        self._height = height

        
    @property
    def PORTRAIT(self):
        return self._width, self._height

    @property
    def LANDSCAPE(self):
        return  self._height,self._width
    



class Paper:
    A6 = PaperSize(297.64, 419.53)
    A5 = PaperSize(419.53, 595.28)
    A4 = PaperSize(595.28, 841.89)
    A3 = PaperSize(841.89, 1190.55)

    



class YpdfMerger:
    width, height = Paper.A4.LANDSCAPE

    positions = [
        fitz.Rect(0, 0, width / 2, height / 2),            # top-left
        fitz.Rect(width / 2, 0, width, height / 2),        # top-right
        fitz.Rect(0, height / 2, width / 2, height),       # bottom-left
        fitz.Rect(width / 2, height / 2, width, height),   # bottom-right
    ]

    def new_sheet(self, out):
        return out.new_page(width=self.width, height=self.height)

    def place(self, sheet, index, src_doc):
        sheet.show_pdf_page(self.positions[index], src_doc, 0)

    # kept for compatibility
    def merge_fromList(self, docs):
        output = fitz.open()
        sheet = self.new_sheet(output)
        for j, doc in enumerate(docs):
            self.place(sheet, j, doc)
        return output


# pdfG = YpdfMerger()
