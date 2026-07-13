import fitz  # PyMuPDF
import os
import arabic_reshaper
from bidi.algorithm import get_display
from pathlib import Path
# Assuming these paths are defined correctly
CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(CURRENT_DIR,"template04.pdf") 
TEMP_OUTPUT_PATH = os.path.join(CURRENT_DIR,"filled_leave_request_temp.pdf")
DOCUMENTS = Path.home() / "Documents"
SAVE_DIR = os.path.join(DOCUMENTS,"pdfOutput")

if  not os.path.exists(SAVE_DIR):
    os.mkdir(SAVE_DIR)

import fitz  # PyMuPDF
import os
from datetime import datetime
import shutil
# ... (Assume configuration paths are defined) ...
css=""
# tall_rect = fitz.Rect(inst.x0-80, inst.y0-12, inst.x1, inst.y1)
# med_rect = fitz.Rect(inst.x0-80, inst.y0-12, inst.x1, inst.y1)
# small_rect = fitz.Rect(inst.x0-80, inst.y0-12, inst.x1, inst.y1)

cahced_instances = []
def fill_pdf_template_fitz(data_batch,general_information, template_path=TEMPLATE_PATH):
    global cahced_instances
    template = fitz.open(template_path) 
    today = datetime.today() 
    for page in template:
        for i,item in enumerate(data_batch):
            section_number=str(i+1)
            item = item |general_information
            j=0
            cached_instence =[]
            for key, value in item.items():
                
                if key=="num" :
                    css="padding-block: 30px; font-size:10px"
                    temp= str(value) 
                    temp+= f"م.و.ح.م/م.ت.ت/"
                    temp+= str(datetime.today().year) 
                    
                    value = temp
                else:
                    css="padding-block: 20px; font-size:20px"
                if len(cahced_instances) ==4 :
                    # print("cahced_instances...",len(cahced_instances) )
                    # print("usingCach...")
                    text_instances= cahced_instances[i][j]
                else:
                    # print("cahced_instances...",len(cahced_instances) )
                    # print("caching...",section_number)
                    text_instances = page.search_for(key+section_number) 
                    cached_instence.append(text_instances)
                j+=1
                html_content = f"""
                <p dir="rtl"  style="font-family:'Estedad';{css};justify-content:center;background-color:transparent; text-align: left;">
                    {value}
                </p>
                """
                for inst in text_instances:
                    if(len(str(value))>15):
                        larger_rect = fitz.Rect(inst.x0-80, inst.y0-12, inst.x1, inst.y1)
                    elif(len(str(value))>10):
                        larger_rect = fitz.Rect(inst.x0-60, inst.y0-12, inst.x1, inst.y1)
                    else:
                        larger_rect = fitz.Rect(inst.x0-20, inst.y0-12, inst.x1, inst.y1)
                    page.draw_rect(inst,fill=(1,1,1),stroke_opacity=0)
                    page.insert_htmlbox(larger_rect,html_content)
            if len(cahced_instances)<4: 
                cahced_instances.append(cached_instence)

    # template.close()
                    # page.apply_redactions() #
    return template


def merge_documents(outFile,doc):
    outFile.insert_pdf(doc)
    





def save_documnet(outFile,output_path=TEMP_OUTPUT_PATH):
    now=datetime.now()
    outFile.save(output_path,garbage=4,deflate=True)
    # if(output_path!=TEMP_OUTPUT_PATH):
    #     print(os.path.join(output_path,f"{str(now).replace(" ","")}.pdf"))
    #     try:
    #         shutil.copy2(TEMP_OUTPUT_PATH,os.path.join(output_path,f"{str(now).replace(" ","").replace(":","-").replace(".","")}.pdf"))
    #     except:
    #         os.mkdir(output_path)
    outFile.close()
    print(f"Successfully created filled PDF at: {TEMP_OUTPUT_PATH}")
    return output_path

def data_split(list,batch_size=4):
    
    return[
        list[i:i+4] for i in range(0,len(list),batch_size)   
    ]

candidates_data =[{'document_number': 1, 'name': 'رضا محمد رضا', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 2, 'name': 'عيساوي محمود ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 3, 'name': 'بوكروشة محمد مهدي ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 4, 'name': 'روار أحمد ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 5, 'name': 'قاسيمي شكيب ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 6, 'name': 'لشتر سفيان ', 'grade': ' طبيب ملازم أول', 'section': '1'}]
# candidates_data =[{'num': 1, 'name': 'رضا محمد رضا', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'num': 2, 'name': 'عيساوي محمود ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'num': 3, 'name': 'بوكروشة محمد مهدي ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'num': 4, 'name': 'روار أحمد ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'num': 5, 'name': 'قاسيمي شكيب ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'num': 6, 'name': 'لشتر سفيان ', 'grade': ' طبيب ملازم أول', 'section': '1'}]

# data = data_split(candidates_data)
# print(data)
general_informations  = {
        "start_date":"dd/mm/yyyy",
		"start_time":"hh:mm",
		"end_date":"DD/MM/YYYY",
		"end_time":"HH:MM",
		"leave_type":"sss",
		"today":"dD/mM/Yyyy"
}
pages = []


def generate_pdf(data,general_informations,callback=None):
    # global TEMP_OUTPUT_PATH
    global cahced_instances
    cahced_instances = []
    out_documnet = fitz.open()
    data = data_split(data)
    today = datetime.today() 
    
    for batch in data:
        page = fill_pdf_template_fitz(batch,general_informations)
        merge_documents(out_documnet,page)

    for page in out_documnet:
            page.write_text()
            
            widgets = list(page.widgets())
            if widgets:
                for widget in widgets:
                    page.delete_widget(widget)


    
    outFilePath = save_documnet(out_documnet,output_path=os.path.join(SAVE_DIR,f"{today.strftime("%Y-%m-%d_%H-%M-%S")}.pdf"))
    
    os.startfile(outFilePath)
    callback()