import math as m
from fractions import *

#фхідні данні V
G = 8
Dsh = 4
UwU2 = 6
L = 270
truzub = 8
Sshpsh = 9
Kuwu = 0.5

#розрахунок другого етапу V
fok = L/(1-(-G))
print('fok = ', fok)
fob = G*fok
print('fob = ', fob)

tguwu = m.tan(m.radians((UwU2/2)))

artan = m.atan(abs(G)*tguwu)
UwU2sh = m.degrees(2*artan)
print('UwU2sh = ', UwU2sh, 'градусів')

Dvhzin = Dsh * abs(G)
print("Dвх.зін = ", Dvhzin)
m = Dvhzin/2

e2 = ((fok**2)*15)/1000
print("e2 = ", e2)

#там К я з прищми брав цю херню треба пізніше написати покищо хай вона буде статичка потім перепиши
k=4
nforprisv = 1.5163

h1 = (m*nforprisv*e2)/(fob*nforprisv-2*m*k)
print('h1 = ', h1)

tgO2forH = -1*tguwu+(m*Kuwu)/fob
print("tgO2 = ", tgO2forH)

H1 = (e2*tgO2forH-fob*(-1*tguwu))/(1-2*(k/nforprisv)*tgO2forH)
print('H1 = ', H1)

H2 = e2*tgO2forH-fob*(-1*tguwu)
print('H2 = ', H2)

D = 2*max(h1, H1, H2)
print('D = ', D)
D = D+3
print('D + тримач = ', D)

#розрахунок призми V
C = 1.781*D
C1=1.363*D
dprism=k*D
print('C = ', C, "\nC1 = ", C1,"\nd = ", dprism)

#розрахунок обєктива V
A = Dvhzin/fob#отут залупа треба буде щось придумати 
print('A = ', A)

#дінні з обєктиву
obf = 100
obA = 1/8
ob2uwu = 15
obSf = -99.96
obSshf = 97.64
obr1 = 48.78
obr2 = 25.99
obr3 = -292.65
obd1 = 1.25
obd2 = 2.5
obSV = 12.5
obn2 = 1.6475
obn3 = 1.5163
#маштабування V
obkm = fob/obf
obf = obf*obkm
obSf = obSf*obkm
obSshf = obSshf*obkm
obr1 = obr1*obkm
obr2 = obr2*obkm
obr3 = obr3*obkm
obd1 = obd1*obkm
obd2 = obd2*obkm
obSV = obSV*obkm
print(obf,obA,ob2uwu,obSf,obSshf,obr1,obr2,obr3,obd1,obd2,obSV, obn2, obn3)

#окуляр V
#          0       1     2       3     4     5    6   7   8    9          10      11
okinfo = [66.22,-31.12,18.03,-13.552,-95.5, 6.0,18.0,5.5,1.5, 24.972336,8.96981,-7.39202]
oknlist = [1.0,1.518296,1.0,1.545137,1.624067,1.0]
okminfo=[]
#маштубування ok V
okkm=fok/okinfo[9]
for i in okinfo:
    i=i*okkm
    okminfo.append(i)
print(okminfo)

#стверення таблички
r = []
r.append(obr1)
r.append(obr2)
r.append(obr3)
r.append(0)
r.append(0)
r.append(okminfo[0])
r.append(okminfo[1])
r.append(okminfo[2])
r.append(okminfo[3])
r.append(okminfo[4])
r.append(0)
d=[]
d.append(obd1)
d.append(obd2)
d.append(obSshf-(dprism/nforprisv)-e2)
d.append(dprism)
d.append(e2-okminfo[11])
d.append(okminfo[5])
d.append(okminfo[6])
d.append(okminfo[7])
d.append(okminfo[8])
d.append(0)
n=[]
n.append(1.0)
n.append(obn2)
n.append(obn3)
n.append(1.0)
n.append(nforprisv)
n.append(oknlist[0])
n.append(oknlist[1])
n.append(oknlist[2])
n.append(oknlist[3])
n.append(oknlist[4])
n.append(oknlist[5])
n.append(1.0)

print(d[4])

#розрахунок третього етапу V
h = [100.0]
tgO = [0.0]

print('\nfirs tgO = 0 \nfirs h = 100')

k = 0

while k < 11:
    try:
        tgOp = (n[k]/n[k+1])*tgO[k]+(((n[k+1]-n[k])/n[k+1])*(h[k]/r[k]))

        tgO.append(tgOp)
        print('\ntgO', k+1, ' = ', tgO[k+1])
    except ZeroDivisionError:
        tgOp = (n[k]/n[k+1])*tgO[k]

        tgO.append(tgOp)
        print('\ntgO', k+1, ' = ', tgO[k+1])
    except:
        print('error: немає стільки значень поц\n')
    print("tgO = ",n[k],'/',n[k+1],'*',tgO[k],'+','((',n[k+1],'-',n[k],')/',n[k+1],')*(',h[k],'/',r[k],')')
    try:
        hp = h[k]-(d[k]*tgO[k+1])
    
        h.append(hp)
        print('h', k+1, ' = ', h[k+1])
        print('hp = ', h[k],'-','(',d[k],'*',tgO[k+1],')')
    except:
        print('h', k+1, ' непотрібно')
    last = k
    k = k+1

per1 = 100/tgO[3]
per2 = 100/tgO[5]
per3 = 100/tgO[last]

print("\nперевірка 1: ", per1, "\nперевірка 2: ", per2,"\nперевірка 3: ", per3)
if abs(per3)>15000:
    print('АХАХАХАХАХАХАХХААХХАХАХАХАХ')