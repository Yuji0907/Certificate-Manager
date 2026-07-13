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

    



class YpdfMerger():
    width, height  = Paper.A4.LANDSCAPE

    positions  = [
            fitz.Rect(0, 0, width/2, height/2),             # Top-left
            fitz.Rect(width/2, 0, width, height/2),          # Top-right
            fitz.Rect(0, height/2, width/2, height),          # Bottom-left
            fitz.Rect(width/2, height/2, width, height),      # Bottom-right
        ]
    def __init__(self):
        pass

    #this function takes a list of pages and mergeThem
    def merge_fromList(self,docs):
        output = fitz.open()
        merged_page = output.new_page(width=self.width, height=self.height)
        for j,doc in enumerate(docs):

            merged_page.show_pdf_page(
                self.positions[j],
                doc,
            )
        return output

    


# pdfG = YpdfMerger()
