
#####################################
# this code is the optimal way to fill pdf without having problem with the arabic text
###############################################
import fitz  # PyMuPDF
import os
from .PdfMerger import YpdfMerger
from datetime import datetime
# path = os.path
from pathlib import Path
CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))
PARENT_DIR= os.path.dirname(CURRENT_DIR)
TEMPLATES_PATH = os.path.join(PARENT_DIR,"templates") 
OUTPUT_PATH = os.path.join(PARENT_DIR,"output") 
FONTS_PATH = os.path.join(PARENT_DIR,"Fonts") 
DOCUMENTS = Path.home() / "Documents"
SAVE_DIR = os.path.join(DOCUMENTS,"pdfOutput")
if  not os.path.exists(SAVE_DIR):
    os.mkdir(SAVE_DIR)

template_name  = "template02.pdf"


# adding fonts archive
archive =fitz.Archive(FONTS_PATH)



merger = YpdfMerger()
Html_cache = {
    "grade":None
}


#load the template and Extract widget positions
template = fitz.open(os.path.join(TEMPLATES_PATH,template_name))
widgetsInfo = [(w.field_name,w.rect) 
               for w in template[0].widgets()]









def get_new_page():
    tempdoc = fitz.open("pdf",template.tobytes())
    tempPage = tempdoc[0]
    return tempdoc, tempPage


def html(data,):
    # print(data)
    return f"""
            <style>
                    @font-face {{
        font-family: "timesbd";
        src: url("timesbd.ttf");
    }}</style>
            <p dir='rtl'  
                style="font-family: timesbd;
                    
                    background-color:transparent;
                    text-align: left;
                    font-size:15px;
                    position:absulote;
                    width:100%;
                    height: 120%;"
            >
               <b> {data}</b>
            </p>"""

def flatten(page):
    for widget in page.widgets():
        page.delete_widget(widget)

def check_Html_cahe(data,field_name):
    print( Html_cache[field_name] is None )




def create_certificate(data):
    doc,page= get_new_page()
    for field_name,rect in widgetsInfo:
        # check_Html_cahe(data,field_name)
        if field_name in data:
            page.insert_htmlbox(rect,html(data[field_name]),archive=archive)

    flatten(page)
    return doc


def fill_general_information(general_information):
    global template
    for w in  template[0].widgets():
        if w.field_name in general_information:
            template[0].insert_htmlbox(w.rect,html(general_information[w.field_name]),archive=archive)
            template[0].delete_widget(w)


outFile = fitz.open()
def open_new_file():
    global outFile
    outFile = fitz.open()

def generate_certeficates(grouped_data,output_path=SAVE_DIR,callback=None):
    global outFile
    data=[]
    for group in grouped_data:
        generalInformation=None
        candidate =group[1]
        generalInformation = group[0] 
        for item in candidate  :
            value = item["num"]
            temp= "الرقم:"
            temp+= str(value) 
            temp+= f"م.و.ح.م/م.ت.ت/"
            temp+= str(datetime.today().year) 
            item["num"] = temp
            data.append(item| generalInformation)
        
    for i in range(0,len(data),4):
        sections = []
        for candidate in data[i:i+4]:
            sections.append( create_certificate(candidate))
        
        outFile.insert_pdf(merger.merge_fromList(sections))
    today =datetime.today()
    outputFile_path = os.path.join(output_path,f"{today.strftime("%Y-%m-%d_%H-%M-%S")}.pdf")
    outFile.save(outputFile_path,garbage=4,deflate=True, use_objstms=1)
    # outFile.save(os.path.join(output_path,"filled.pdf"))
    os.startfile(outputFile_path)
    if(callback):
        callback()


# generate_certeficates([{"name":"يونس بن زعمة","school":"المدرسة الوطنية للحماية المدنية"}])
