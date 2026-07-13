# from pypdf import PdfReader,PdfWriter
# reader = PdfReader("template\\formTestlibre.pdf")
# print(reader.get_fields())
# import arabic_reshaper
# from bidi.algorithm import get_display
# writer = PdfWriter()
# writer.clone_document_from_reader(reader)
# fields = {
#     "Name01":"يونس",
#     "Name02":"يونس",
#     "Name03":"يونس",
#     "Name04":"يونس",

# }

# writer.update_page_form_field_values(writer.pages[0],fields=fields)


# with open("filledForm.pdf","wb") as f :
#     writer.write(f)



    




# from pypdf import PdfReader, PdfWriter, Transformation
# from pypdf._page import PageObject

# reader= PdfReader("small.pdf")
# writer = PdfWriter()

# # pageType = "landscape"

# # portrait
# A4_WIDTH = 595.276
# A4_HEIGHT = 841.89


# # landscape
# A4_WIDTH = 841.89
# A4_HEIGHT =595.276 



# HALF_W = A4_WIDTH / 2
# HALF_H = A4_HEIGHT / 2

# pages = reader.pages
# print(pages)
# for i in range(0, len(pages), 4):
#     out_page = PageObject.create_blank_page(
#         width=A4_WIDTH,
#         height=A4_HEIGHT
#     )

#     positions = [
#         (0, HALF_H),       # Top-left
#         (HALF_W, HALF_H),  # Top-right
#         (0, 0),            # Bottom-left
#         (HALF_W, 0),       # Bottom-right
#         ]

#     print("newPage")
#     for j in range(4):
#         if i + j >= len(pages):
#             break
#         page = pages[i + j].clone(writer)
#         print(type(page))
#         w = float(page.mediabox.width)
#         h = float(page.mediabox.height)

#         # Scale to fit one quarter of the A4 page
#         print(HALF_W)
#         print(w)
#         scale = min(HALF_W / w, HALF_H / h) # revisit

#         page.add_transformation(
#             Transformation()
#             .translate(
#                 positions[j][0],
#                 positions[j][1]
#             )
#         )

#         out_page.merge_page(page)

#     writer.add_page(out_page)

# with open("output.pdf", "wb") as f:
#     writer.write(f)






    # from pypdf import PdfReader, PdfWriter, Transformation
# from pypdf._page import PageObject
# from copy import deepcopy

# reader = PdfReader("A6form_template.pdf")
# print(reader.get_fields())
# # candidates_data =[{'document_number': 1, 'name': 'رضا محمد رضا', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 2, 'name': 'عيساوي محمود ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 3, 'name': 'بوكروشة محمد مهدي ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 4, 'name': 'روار أحمد ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 5, 'name': 'قاسيمي شكيب ', 'grade': ' طبيب ملازم أول', 'section': '1'}, {'document_number': 6, 'name': 'لشتر سفيان ', 'grade': ' طبيب ملازم أول', 'section': '1'}]
# candidates_data=[{"name":"ايشسيي","grade":"شيشسس"}]
# # # portrait
# # A4_WIDTH = 595.276
# # A4_HEIGHT = 841.89


# # landscape
# A4_WIDTH = 841.89
# A4_HEIGHT =595.276 


# HALF_W = A4_WIDTH / 2
# HALF_H = A4_HEIGHT / 2


# outFile= PdfWriter()
# writer = PdfWriter()
# writer.clone_document_from_reader(reader)
# section_num = 0

# out_page=PageObject.create_blank_page(
#         width=A4_WIDTH,
#         height=A4_HEIGHT
#         )


# positions = [
#     (0, HALF_H),       # Top-left
#     (HALF_W, HALF_H),  # Top-right
#     (0, 0),            # Bottom-left
#     (HALF_W, 0),       # Bottom-right
#     ]
    
# for fields in candidates_data:
#     # creating a new page when you generate more than four sections 
#     if(section_num>=4 or section_num>= len(candidates_data)):
#         section_num=0
#         outFile.add_page(out_page)
#         out_page = PageObject.create_blank_page(
#         width=A4_WIDTH,
#         height=A4_HEIGHT
#         )

    
#     writer.update_page_form_field_values(writer.pages[0],fields=fields,auto_regenerate=True)
#     page = writer.pages[0]
#     page.cropbox = out_page.mediabox



#     w = float(page.mediabox.width)
#     h = float(page.mediabox.height)

#     # Scale to fit one quarter of the A4 page
#     print(HALF_W)
#     print(w)
#     scale = min(HALF_W / w, HALF_H / h) # revisit
#     print("positions")
#     print(positions[section_num][0],
#             positions[section_num][1])
#     page.add_transformation(
#         Transformation()
#         .translate(
#             positions[section_num][0],
#             positions[section_num][1]
#         )
#     )

#     out_page.merge_page(page)
#     section_num +=1

# section_num=0
# outFile.add_page(out_page)


# with open("output.pdf", "wb") as f:
#     outFile.write(f)




# # from pypdf import PdfReader, PdfWriter, Transformation
# # from pypdf._page import PageObject
# # from copy import deepcopy

# # # pageType = "landscape"

# # # portrait
# # # A4_WIDTH = 595.276
# # # A4_HEIGHT = 841.89


# # # landscape
# # A4_WIDTH = 841.89
# # A4_HEIGHT =595.276 



# # HALF_W = A4_WIDTH / 2
# # HALF_H = A4_HEIGHT / 2

# # pages = reader.pages
# # print(pages)
# # for i in range(0, len(pages), 4):
# #     out_page = PageObject.create_blank_page(
# #         width=A4_WIDTH,
# #         height=A4_HEIGHT
# #     )
# #     out_page.cropbox =out_page.mediabox

# #     positions = [
# #         (0, HALF_H),       # Top-left
# #         (HALF_W, HALF_H),  # Top-right
# #         (0, 0),            # Bottom-left
# #         (HALF_W, 0),       # Bottom-right
# #         ]

# #     print("newPage")
# #     for j in range(4):
# #         if i + j >= len(pages):
# #             break
# #         page = deepcopy( pages[i + j])
# #         page.cropbox = out_page.mediabox
# #         print(type(page))
# #         w = float(page.mediabox.width)
# #         h = float(page.mediabox.height)

# #         # Scale to fit one quarter of the A4 page
# #         print(HALF_W)
# #         print(w)
# #         scale = min(HALF_W / w, HALF_H / h) # revisit
# #         print("positions")
# #         print(positions[j][0],
# #                 positions[j][1])
# #         page.add_transformation(
# #             Transformation()
# #             .translate(
# #                 positions[j][0],
# #                 positions[j][1]
# #             )
# #         )

# #         out_page.merge_page(page)

# #     writer.add_page(out_page)

# # with open("output.pdf", "wb") as f:
# #     writer.write(f)















from copy import deepcopy

from pypdf import PdfReader, PdfWriter, Transformation
from pypdf._page import PageObject
from pypdf.generic import NameObject
from io import BytesIO


TEMPLATE = "A6form_template.pdf"
OUTPUT = "output.pdf"
candidates_data = [
    {"name": "شسيسشيس", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
    # {"name": "asasasa", "grade": "18"},
    # {"name": "اسشاشسيش", "grade": "18"},
]   


# A4 Landscape (points)
A4_WIDTH = 841.89
A4_HEIGHT = 595.276

HALF_W = A4_WIDTH / 2
HALF_H = A4_HEIGHT / 2

positions = [
    (0, HALF_H),        # Top Left
    (HALF_W, HALF_H),   # Top Right
    (0, 0),             # Bottom Left
    (HALF_W, 0),        # Bottom Right
]

output = PdfWriter()


def new_a4_page():
    return PageObject.create_blank_page(
        width=A4_WIDTH,
        height=A4_HEIGHT
    )


sheet = new_a4_page()
section = 0
i=0
for candidate in candidates_data:

    # Load a fresh copy of the template
    reader = PdfReader(TEMPLATE)
    print(reader.get_fields())

    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    writer.set_need_appearances_writer() 
    # Fill the form
    writer.update_page_form_field_values(
        writer.pages[0],
        fields=candidate,
    )



    temp_buffer = BytesIO()
    writer.write(temp_buffer)
    temp_buffer.seek(0)
    
    flattened_reader = PdfReader(temp_buffer)
    page = flattened_reader.pages[0]


    page.cropbox = sheet.mediabox


    # Original A6 size
    w = float(page.mediabox.width)
    h = float(page.mediabox.height)

    # Scale to fit quarter of A4
    scale = min(HALF_W / w, HALF_H / h)

    x, y = positions[section]
    # if "/Annots" in page:
    #     del page[NameObject("/Annots")]

    page.add_transformation(
        Transformation()
        .scale(scale)
        .translate(x, y)
    )

    sheet.merge_page(page)

    section += 1

    # Sheet is full
    if section == 4:
        output.add_page(sheet)
        sheet = new_a4_page()
        section = 0

# Add the last partially-filled sheet
if section > 0:
    output.add_page(sheet)

with open(OUTPUT, "wb") as f:
    output.write(f)

print("Done.")