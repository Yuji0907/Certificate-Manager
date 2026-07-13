
import pandas as pd
import sqlite3
from data_base import Database
import hashlib
from barcode import Code128
from barcode.writer import ImageWriter

items = ["younes,Math,Tiaret,07122001", "Bob", "Charlie"]
hashes = []


def verifyCode(code):
    for item in items:
        hash_value = hashlib.sha256(",".join(item).encode()).hexdigest()
        if( hash_value == code):
            return item
    return "doesnt existed"


def NameWithpoints(points_list):
    for point in points_list:
        name = verifyCode(point[0])
        print(name,point[1])
        




###########################################
# barCode generating

# for item in items:
#     hash_value = hashlib.sha256(",".join(item).encode()).hexdigest()
#     hashes.append(hash_value)

# print(hashes) 
# # # df = pd.read_excel("data4.xlsx")

# # hash_value = "2cf24dba5fb0a30e26e83b2ac5b9e29e"
# for idnx,item  in enumerate(hashes):
#     barcode = Code128(item, writer=ImageWriter())
#     barcode.save(f"barCode\\hash_barcode{idnx}")



#########################################
# decode 
import cv2
from pyzbar.pyzbar import decode

barcode_link = f"barCode\\hash_barcode{0}.png"
print(barcode_link)
img = cv2.imread(barcode_link)

barcodes = decode(img)
points_list = []
for barcode in barcodes:
    data = barcode.data.decode("utf-8")
    print("data", data)
    point = input("enter points")
    points_list.append([data,point])



print(points_list)
NameWithpoints(points_list)

# print(verifyCode(data))