from datetime import datetime

today = datetime.today()
value= str(10) 
value+= f"م.و.ح..م/م.ت.ت/"
value+= str(today.year) 
# temp= f"م.و.ح..م/م.ت.ت/"
print(value)