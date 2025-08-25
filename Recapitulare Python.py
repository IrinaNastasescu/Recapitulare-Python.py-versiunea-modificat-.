#Capitolul 1
#print ("--Tipuri : int/float/bool/None--")
x,y = 2,3.5
print(type(x), type(y), type(True), type(None))
text = "Python"
print(len(text))
text="Python"
print(text[0]) # primul caracter
print(text[3]) # al treilea caracter
print(text[3:5])# intre 3- 5 caractere interval deschis
print(text[-1]) # ultimul caracter
#Recapitulare indexare+slicing
#  INDEXARE
lista=("mere","pere","banane")
print(lista)
print(lista[0])
print(lista[1])
print(lista[-1])
print(lista[0:2])
# SLICING, folosim : intre pozitii
litere = ("a","b","c","d","e")
print(litere[1:4])# ,b,c,d
print(litere[:3]) # a,b,c
print(litere[2:]) #  de la index 2 pana la final c,d,e
print(litere[::-1]) # invers e,d,c,b,a

"""Indexarea = accesarea unui element prin poziție (x[0], x[-1]).

Slicing = extragerea unui sub-tuplu sau sub-șir (x[1:4], x[::-1]).

Tuplurile = colecții ordonate, dar immutabile (nu se schimbă după ce sunt create)."""

# Operatori matematici
a=10
b=20
print(a+b) # 0
print(a-b)#-10
print(a*b) # 200
print(a/b) # 10/20 = 0.5
print(a*b) # 200
print(a//b) # 0 impartire intreaga fara rest FLOOR DIVISION 10/20=0.5=0
print(a%b) # 10 Operatorul % – restul împărțirii (modulo) 10Pentru că 20 intră de 0 ori în 10, restul este tot 10.
print(a**b) # 100000000000000000000 10 la putere 20

x=10
y=4
z=3
print( x ** y)
print(x ** z)
"""Operatorii principali
Operator	Exemplu (a=10, b=20)	Rezultat	Explicație
+	a + b	30	Adunare
-	a - b	-10	Scădere
*	a * b	200	Înmulțire
/	a / b	0.5	Împărțire (rezultat float)
//	a // b	0	Împărțire întreagă (floor division)
%	a % b	10	Restul împărțirii (modulo)
**	a ** 2	100	Ridicare la putere (10² = 100)"""
print("Recapitulare actualizata")