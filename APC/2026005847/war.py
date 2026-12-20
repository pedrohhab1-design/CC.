
# dados 

import random

da1 = random.randint(1, 6)
da2 = random.randint(1, 6)
da3 = random.randint(1, 6)

dd1 = random.randint(1, 6)
dd2 = random.randint(1, 6)
dd3 = random.randint(1, 6)

#print(f"{da1}{da2}{da3}")

# usar função sort (MA MD) (mA mD) (mmA mmD)
a = 0
b = 0


Ma = 0
mA = 0
mmA = 0


if da1 > da2:
    mmA = da2
    mA = da1
else:
   mmA = da1
   mA = da2

#print (f"{Ma}{mA}{mmA}")

if mA < da3:
    mA == da3
else:
   Ma = mA
   mA = da3

#print (f"{Ma}{mA}{mmA}")

if mmA > mA:
    a = mmA
    b = mA
    mA = a
    mmA = b
else:
   mmA = mmA
   mA = mA

#print (f"{Ma}{mA}{mmA}")



a = 0
b = 0


Md = 0
mD = 0
mmD = 0


if dd1 > dd2:
    mmD = dd2
    mD = dd1
else:
   mmD = dd1
   mD = dd2

#print (f"{Md}{mD}{mmD}")

if mD < dd3:
    mD == dd3
else:
   Md = mD
   mD = dd3

#print (f"{Md}{mD}{mmD}")

if mmD > mD:
    a = mmD
    b = mD
    mD = a
    mmD = b
else:
   mmD = mmD
   mD = mD

#print (f"{Md}{mD}{mmD}")




# valor final + resultado


V1 : str
V2 : str
V3 : str

RR : str

if Ma > Md:
	V1 = "Ataque vence"
else: 
	V1 = "Defesa vence"
	
if mA > mD:
	V2 = "Ataque vence"
else: 
	V2 = "Defesa vence"
	
	
if mmA > mmD:
	V3 = "Ataque vence"
else: 
	V3 = "Defesa vence"
	
	

print (f"{mA} (ataque) x {mD} (defesa): {V1}")
print (f"{mA} (ataque) x {mD} (defesa): {V2}")
print (f"{mmA} (ataque) x {mmD} (defesa): {V3}")

if V1 == "Ataque vence" or V2 == "Ataque vence" or V3 == "Ataque vence":
	RR = "O territorio foi ocupado pelo atacante"
else:
	RR = "O territorio não foi ocupado pelo atacante"
	
print(RR)