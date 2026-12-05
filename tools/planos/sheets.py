from lib import S, C
sheets=[]  # (id, title, caption, S)

# ---------- 1a. Alimentación ----------
s=S(1100,520,'Alimentación')
# J1
J=s.comp(30,90,110,'J1','jack 5,5 × 2,1',R=['+ (centro)','−'],top=46)
yP,yG=J['+ (centro)'][1],J['−'][1]
s.text(85,70,'Fuente 12 V / 3 A',12,'middle',700)
# F1 PTC
s.wire([J['+ (centro)'],(175,yP)],'12v')
s.add(f'<rect x="175" y="{yP-8}" width="44" height="16" fill="none" stroke="currentColor" stroke-width="1.6"/>')
s.add(f'<line x1="179" y1="{yP+10}" x2="215" y2="{yP-10}" stroke="currentColor" stroke-width="1.4"/>')
s.text(197,yP-16,'F1  PTC 2 A',11,'middle',600)
s.wire([(219,yP),(260,yP)],'12v')
# D1 diode (anode left)
s.add(f'<polygon points="260,{yP-10} 260,{yP+10} 280,{yP}" fill="none" stroke="currentColor" stroke-width="1.8"/><line x1="281" y1="{yP-10}" x2="281" y2="{yP+10}" stroke="currentColor" stroke-width="2.4"/>')
s.text(271,yP-16,'D1  1N5822',11,'middle',600)
s.text(266,yP+26,'franja = cátodo',10,'middle')
s.wire([(281,yP),(470,yP)],'12v')
s.dot(340,yP,'12v'); s.cap(340,yP,'C1  470 µF/25 V','12v',True)
s.flag(250,yP-46,'12v','+12V (regleta)')
# to TMC (phase 5)
s.dot(410,yP,'12v'); s.wire([(410,yP),(410,yP-50),(470,yP-50)],'12v')
s.text(478,yP-46,'→ TMC2209 VM (fase 5), cable 20 AWG',12,weight=600,color=C['12v'])
# buck
B=s.comp(480,yP-30,140,'Buck 12 → 5 V','MP1584 / LM2596',L=['IN+','IN−'],R=['OUT+','OUT−'],top=46)
s.wire([(470,yP),(470,B['IN+'][1]),B['IN+']],'12v')
s.text(550,B['IN−'][1]+44,'ajustar a 5,05 V sin carga',11,'middle',italic=True)
# 5V node
y5=B['OUT+'][1]
s.wire([B['OUT+'],(1060,y5)],'5v')
s.dot(680,y5,'5v'); s.cap(680,y5,'470 µF','5v',True)
s.flag(700,y5-24,'5v','+5V (riel de A)')
# branch to ESP32 5V with jumper
s.dot(820,y5,'5v'); s.wire([(820,y5),(820,y5+70)],'5v',dash=True)
s.text(830,y5+40,'puente: quitar con USB',11,weight=700,color=C['12v'])
E=s.comp(760,y5+80,120,'ESP32','DevKitC',L=['5V','3V3','GND'],top=42)
s.wire([(820,y5+70),(740,y5+70),(740,E['5V'][1]),E['5V']],'5v',dash=True)
# 3V3 rail
s.wire([E['3V3'],(720,E['3V3'][1]),(720,E['3V3'][1]+80),(1060,E['3V3'][1]+80)],'3v3')
s.flag(905,E['3V3'][1]+60,'3v3','+3V3 (riel de B)')
s.gndw(E['GND'][0]-10,E['GND'][1]); s.wire([E['GND'],(E['GND'][0]-10,E['GND'][1])],'gnd')
s.note(760,E['3V3'][1]+104,['HX711, VL53L0X ×2, DS3231, VIO del TMC2209','y todas las resistencias de pull-up'],11.5)
# L filter
s.wire([(940,y5),(940,y5+0)],'5v')
yr=y5+170
s.dot(960,y5,'5v'); s.wire([(960,y5),(960,y5+30)],'5v')
# inductor vertical bumps
s.add(f'<path d="M960 {y5+30} q10 6 0 12 q10 6 0 12 q10 6 0 12 q10 6 0 12" fill="none" stroke="currentColor" stroke-width="2"/>')
s.text(976,y5+52,'L1  10 µH',11,weight=600)
s.wire([(960,y5+78),(960,y5+100),(1000,y5+100)],'5vrf')
s.dot(980,y5+100,'5vrf')
s.cap(980,y5+100,'220 µF','5vrf',True,lab_side=-1)
s.wire([(1000,y5+100),(1040,y5+100)],'5vrf'); s.dot(1020,y5+100,'5vrf'); s.cap(1020,y5+100,'100 nF','5vrf')
s.flag(1040,y5+100,'5vrf','+5V_RF',anchor='end') if False else None
s.text(1000,y5+170,'+5V_RF → solo RDM6300',12,'middle',700,C['5vrf'])
s.note(900,y5-30,['ESP32 (sin USB), ULN2003, LEDs,','74AHCT125, zumbador'],11.5)
# ground bus
yg=470
s.wire([J['−'],(150,yG),(150,yg),(1060,yg)],'gnd',w=2.6)
s.wire([B['IN−'],(460,B['IN−'][1]),(460,yg)],'gnd'); s.dot(460,yg,'gnd')
s.wire([B['OUT−'],(640,B['OUT−'][1]),(640,yg)],'gnd'); s.dot(640,yg,'gnd')
s.text(1060,yg-8,'GND común (estrella desde C1)',12,'end',700)
sheets.append(('fase-1-alimentacion','Fase 1 · Alimentación',
 'La fuente entra por J1, pasa por el fusible F1 y el diodo D1 (protección de polaridad) y forma el riel de 12 V. El buck lo baja a 5 V; una bobina y dos condensadores separan un 5 V limpio solo para el lector. El 3,3 V sale del regulador del ESP32. Nunca USB y el puente de 5V a la vez.',s))

# ---------- 1b. Interfaz ----------
s=S(1100,620,'Interfaz')
E=s.comp(30,60,130,'ESP32','DevKitC',R=['GPIO23','GPIO4','GPIO34','GPIO35'],pitch=130,top=40)
U=s.comp(330,60,170,'U1  74AHCT125','DIP-14',L=['2  1A','1  1OE','7  GND'],R=['3  1Y','14  VCC'],top=46)
s.wire([E['GPIO23'],(240,E['GPIO23'][1]),(240,U['2  1A'][1]),U['2  1A']],'sig')
s.text(200,E['GPIO23'][1]-6,'LED_DIN',11,'middle',600,C['sig'])
s.wire([U['1  1OE'],(300,U['1  1OE'][1]),(300,U['7  GND'][1])],'gnd'); s.dot(300,U['7  GND'][1],'gnd')
s.wire([U['7  GND'],(285,U['7  GND'][1])],'gnd'); s.gndw(285,U['7  GND'][1])
yv=U['14  VCC'][1]
s.wire([U['14  VCC'],(600,yv)],'5v'); s.text(606,yv+4,'+5V',11,'start',700,C['5v'])
s.dot(545,yv,'5v'); s.cap(545,yv,'100 nF','5v')
y1=U['3  1Y'][1]
s.res(U['3  1Y'][0],y1,640,y1,'330 Ω')
xs=[660,810,960]
for i,x in enumerate(xs):
    L=s.comp(x,y1-30,100,f'LED{i+1}','WS2812B',L=['DIN','+5V','GND'],R=['DOUT'],pitch=24,top=38)
    if i==0: s.wire([(640,y1),L['DIN']],'sig')
    else: s.wire([prev,(prev[0]+10,prev[1]),(prev[0]+10,L['DIN'][1]),L['DIN']],'sig')
    prev=L['DOUT']
    if True:
        s.wire([L['+5V'],(L['+5V'][0]-6,L['+5V'][1])],'5v'); s.text(L['+5V'][0]-9,L['+5V'][1]+4,'+5V',10,'end',700,C['5v'])
        s.wire([L['GND'],(L['GND'][0]-6,L['GND'][1])],'gnd'); s.text(L['GND'][0]-9,L['GND'][1]+4,'GND',10,'end',700)
    else:
        s.wire([L['+5V'],(630,L['+5V'][1]),(630,L['+5V'][1]+0)],'5v'); s.wire([L['GND'],(645,L['GND'][1]),(645,L['GND'][1]+10)],'gnd'); s.gnd(645,L['GND'][1]+10)
        s.wire([(630,L['+5V'][1]),(630,yv+30)],'5v') if False else None
s.text(630,L['GND'][1]+0,'',10)
s.note(560,500,['74AHCT125: pines 4, 10, 13 (OE sin usar) → +5V;','pines 5, 9, 12 (entradas sin usar) → GND.','DOUT del LED3 queda libre.'],11.5)
# Buzzer
yb=E['GPIO4'][1]
s.res(E['GPIO4'][0],yb,330,yb,'1 kΩ')
s.text(200,yb+20,'BUZ',11,'middle',600,C['sig'])
Q=s.comp(340,yb-34,130,'Q1  2N2222','NPN',L=['B'],R=['C','E'],pitch=26,top=46)
s.wire([(330,yb),(330,Q['B'][1]),Q['B']],'sig')
s.wire([Q['E'],(500,Q['E'][1])],'gnd'); s.gndw(500,Q['E'][1])
s.wire([Q['C'],(560,Q['C'][1])],'sig')
BZ=s.comp(600,Q['C'][1]-46,140,'BZ1','zumbador activo 5 V',L=['−'],R=['+'],top=46)
s.wire([(560,Q['C'][1]),(560,BZ['−'][1]),BZ['−']],'sig')
s.wire([BZ['+'],(780,BZ['+'][1])],'5v'); s.text(786,BZ['+'][1]+4,'+5V',11,'start',700,C['5v'])
# Buttons
for name,lbl in (('GPIO34','RACIÓN (BTN_FEED)'),('GPIO35','SET (BTN_SET)')):
    y=E[name][1]; xn=250
    s.wire([E[name],(xn,y)],'sig'); s.dot(xn,y,'sig')
    s.res(xn,y,xn,y-56,'10 kΩ',lab_side=1); s.pwr(xn,y-56,'3v3',10)
    s.wire([(xn,y),(340,y)],'sig'); s.switch(340,y,420,lbl); s.wire([(420,y),(450,y)],'gnd'); s.gndw(450,y)
s.note(560,E['GPIO34'][1]+20,['Sin pulsar: el GPIO lee 3,3 V (alto). Pulsado: 0 V (bajo).','GPIO34 y GPIO35 no tienen pull-up interno.','Transistor: mira su hoja de datos; el orden E-B-C cambia según el modelo.'],11.5)
sheets.append(('fase-1-interfaz','Fase 1 · LEDs, zumbador y botones',
 'El 74AHCT125 sube la señal de 3,3 V del GPIO23 a 5 V para la cadena de tres WS2812B. El GPIO4 activa el zumbador a través del transistor Q1. Cada botón une su GPIO a GND, con una resistencia de 10 kΩ que lo mantiene en alto cuando está suelto.',s))
sheets.insert(1,sheets.pop())

# ---------- 2. RFID ----------
s=S(1000,380,'RFID')
E=s.comp(30,80,130,'ESP32','DevKitC',R=['GPIO16'],top=40)
R_=s.comp(560,60,150,'RDM6300','lector 125 kHz',L=['TX','RX','+5V','GND'],R=['ANT1','ANT2'],top=46)
y=E['GPIO16'][1]
s.wire([E['GPIO16'],(330,y)],'sig'); s.dot(330,y,'sig')
s.text(230,y-8,'RF_RX',11,'middle',600,C['sig'])
s.res(330,y,330,y+90,'20 kΩ',lab_side=-1); s.gndw(330,y+90)
s.wire([(330,y),(380,y),(380,R_['TX'][1])],'sig')
s.res(380,R_['TX'][1],R_['TX'][0],R_['TX'][1],'10 kΩ')
s.add(f'<text x="{R_["RX"][0]-14}" y="{R_["RX"][1]+4}" font-size="13" text-anchor="end" fill="currentColor">✕ sin conectar</text>')
s.wire([R_['+5V'],(520,R_['+5V'][1])],'5vrf'); s.flag(520,R_['+5V'][1],'5vrf',anchor='end')
s.wire([R_['GND'],(530,R_['GND'][1]),(530,R_['GND'][1]+14)],'gnd'); s.gnd(530,R_['GND'][1]+14)
# antenna coil
ax=780; ay=(R_['ANT1'][1]+R_['ANT2'][1])/2
s.wire([R_['ANT1'],(ax,R_['ANT1'][1])],'ant'); s.wire([R_['ANT2'],(ax,R_['ANT2'][1])],'ant')
s.add(f'<rect x="{ax}" y="{ay-40}" width="120" height="80" rx="14" fill="none" stroke="{C["ant"]}" stroke-width="2.4"/><rect x="{ax+10}" y="{ay-30}" width="100" height="60" rx="10" fill="none" stroke="{C["ant"]}" stroke-width="2.4"/>')
s.text(ax+60,ay+62,'Antena del kit',12,'middle',700)
s.text(ax+60,ay+78,'vertical en el borde delantero',11,'middle')
s.text(ax+60,ay+93,'cable ≤ 15 cm, sin metal cerca',11,'middle')
s.note(40,280,['Divisor: 5 V × 20k / (10k + 20k) = 3,3 V, lo máximo que acepta el GPIO16.','+5V_RF es la salida del filtro LC de la fase 1: nunca el +5V general.'],12)
sheets.append(('fase-2-rfid','Fase 2 · Lector RFID',
 'El RDM6300 se alimenta del +5V_RF filtrado. Su salida TX es de 5 V, así que pasa por un divisor de 10 kΩ y 20 kΩ antes de llegar al GPIO16. La antena va a ANT1 y ANT2 y no tiene polaridad.',s))

# ---------- 3. Báscula ----------
s=S(1000,360,'Báscula')
E=s.comp(30,60,130,'ESP32','DevKitC',R=['GPIO32','GPIO33'],top=40)
H=s.comp(380,40,150,'HX711','amplificador',L=['DT','SCK','VCC','GND'],R=['E+','E−','A−','A+'],top=46)
s.wire([E['GPIO32'],(260,E['GPIO32'][1]),(260,H['DT'][1]),H['DT']],'sig')
s.wire([E['GPIO33'],(240,E['GPIO33'][1]),(240,H['SCK'][1]),H['SCK']],'sig')
s.text(210,E['GPIO32'][1]-6,'HX_DT',11,'middle',600,C['sig']); s.text(200,E['GPIO33'][1]+16,'HX_SCK',11,'middle',600,C['sig'])
s.wire([H['VCC'],(330,H['VCC'][1])],'3v3'); s.flag(330,H['VCC'][1],'3v3',anchor='end'); s.dot(345,H['VCC'][1],'3v3')
s.cap(345,H['VCC'][1],'100 nF','3v3',lab_side=-1) if False else None
s.wire([H['GND'],(350,H['GND'][1]),(350,H['GND'][1]+14)],'gnd'); s.gnd(350,H['GND'][1]+14)
cols={'E+':'#d1342b','E−':'#555','A−':'#9a9a9a','A+':'#1c9a4a'}
names={'E+':'rojo','E−':'negro','A−':'blanco','A+':'verde'}
cx=760
for k,v in cols.items():
    x0,y0=H[k]; s.add(f'<polyline points="{x0},{y0} {cx},{y0}" fill="none" stroke="{v}" stroke-width="3"/>')
    s.text(x0+20,y0-5,names[k],11,weight=600)
s.add(f'<rect x="{cx}" y="{H["E+"][1]-18}" width="200" height="{H["A+"][1]-H["E+"][1]+36}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.6"/>')
s.text(cx+100,H['E+'][1]+22,'Celda de carga 1 kg',14,'middle',700)
s.text(cx+100,H['E+'][1]+40,'flecha hacia abajo',11,'middle')
s.note(40,250,['Los colores son los habituales: si al poner peso la lectura baja, intercambia A+ y A−.','HX711 a +3V3, con un condensador de 100 nF entre VCC y GND junto al módulo.'],12)
sheets.append(('fase-3-bascula','Fase 3 · Báscula',
 'La celda de carga va al HX711 por sus cuatro hilos de color. El HX711 se alimenta a 3,3 V y entrega la lectura al ESP32 por DT (GPIO32) y SCK (GPIO33).',s))

# ---------- 4. I2C ----------
s=S(1100,470,'I2C')
E=s.comp(30,60,130,'ESP32','DevKitC',R=['GPIO21','GPIO22','GPIO18','GPIO19'],top=40)
ySDA,ySCL=E['GPIO21'][1],E['GPIO22'][1]
s.wire([E['GPIO21'],(1060,ySDA)],'i2c',w=2.6); s.wire([E['GPIO22'],(1060,ySCL)],'i2c',w=2.6)
s.text(1060,ySDA-6,'SDA',12,'end',700,C['i2c']); s.text(1060,ySCL+16,'SCL',12,'end',700,C['i2c'])
s.dot(220,ySDA,'i2c'); s.res(220,ySDA,220,ySDA-50,'4,7 kΩ'); s.pwr(220,ySDA-50,'3v3',10)
s.dot(260,ySCL,'i2c'); s.res(260,ySCL,260,ySCL+44,'4,7 kΩ'); s.wire([(260,ySCL+44),(260,ySCL+52)],'3v3'); s.add(f'<line x1="250" y1="{ySCL+52}" x2="270" y2="{ySCL+52}" stroke="{C["3v3"]}" stroke-width="3"/>'); s.text(276,ySCL+57,'+3V3',12,'start',700,C['3v3'])
mods=[(400,'VL53L0X','presencia → 0x30',['SDA','SCL','XSHUT','VIN','GND'],'GPIO18'),
      (630,'VL53L0X','nivel tolva → 0x29',['SDA','SCL','XSHUT','VIN','GND'],'GPIO19'),
      (860,'DS3231','reloj → 0x68',['SDA','SCL','VCC','GND'],None)]
ytop=230
for i,(x,n,sub,pins,xs) in enumerate(mods):
    M=s.comp(x,ytop,150,n,sub,L=pins,top=44)
    xa=x-30-i*0
    s.wire([M['SDA'],(x-22,M['SDA'][1]),(x-22,ySDA)],'i2c'); s.dot(x-22,ySDA,'i2c')
    s.wire([M['SCL'],(x-36,M['SCL'][1]),(x-36,ySCL)],'i2c'); s.dot(x-36,ySCL,'i2c')
    if xs:
        ye=E[xs][1]; yl=M['XSHUT'][1]; xx=x-50
        # route xshut: from ESP32 along its row to xx then down
        s.wire([E[xs],(xx,ye) if False else (180+i*14,ye),(180+i*14,ytop-14-i*14),(xx,ytop-14-i*14),(xx,yl),M['XSHUT']],'sig')
        s.text(xx-6,yl-6,xs,10.5,'end',600,C['sig'])
    vk='VIN' if 'VIN' in M else 'VCC'
    s.wire([M[vk],(x-62,M[vk][1])],'3v3'); s.text(x-66,M[vk][1]+4,'+3V3',10.5,'end',700,C['3v3'])
    s.wire([M['GND'],(x-62,M['GND'][1])],'gnd'); s.text(x-66,M['GND'][1]+4,'GND',10.5,'end',700)
s.note(40,ytop+30,['Los cables que se cruzan','sin punto no se tocan.','','Una sola pareja de','pull-ups de 4,7 kΩ','para todo el bus.','','100 nF entre VCC y','GND de cada módulo.','','DS3231 con pila CR2032','(SQW y 32K libres).'],11.5)
sheets.append(('fase-4-i2c','Fase 4 · Bus I²C: presencia, nivel y reloj',
 'Los tres módulos comparten SDA (GPIO21) y SCL (GPIO22) con una sola pareja de pull-ups. Los dos VL53L0X salen de fábrica con la misma dirección: el firmware los enciende uno a uno con XSHUT (GPIO18 y GPIO19) y cambia el de presencia a 0x30.',s))

# ---------- 5. Dispensado ----------
s=S(1100,520,'Dispensado')
E=s.comp(30,60,130,'ESP32','DevKitC',R=['GPIO27','GPIO26','GPIO25','GPIO39'],pitch=34,top=40)
T=s.comp(420,40,160,'TMC2209','modo standalone',L=['EN','STEP','DIR','MS1','MS2','VIO','GND'],R=['VM','GND ','1A','1B','2A','2B'],top=46)
s.wire([E['GPIO27'],(300,E['GPIO27'][1]),(300,T['EN'][1]),T['EN']],'sig'); s.dot(300,T['EN'][1],'sig')
s.res(300,T['EN'][1],300,T['EN'][1]-56,'10 kΩ',lab_side=-1); s.pwr(300,T['EN'][1]-56,'3v3',8)
s.wire([E['GPIO26'],(330,E['GPIO26'][1]),(330,T['STEP'][1]),T['STEP']],'sig')
s.wire([E['GPIO25'],(360,E['GPIO25'][1]),(360,T['DIR'][1]),T['DIR']],'sig')
s.text(220,E['GPIO27'][1]-6,'EN (activo bajo)',10.5,'middle',600,C['sig'])
s.text(220,E['GPIO26'][1]-6,'STEP',10.5,'middle',600,C['sig']); s.text(220,E['GPIO25'][1]-6,'DIR',10.5,'middle',600,C['sig'])
for p in ('MS1','MS2'):
    s.wire([T[p],(395,T[p][1])],'gnd')
s.wire([(395,T['MS1'][1]),(395,T['GND'][1])],'gnd'); s.wire([T['GND'],(395,T['GND'][1])],'gnd'); s.dot(395,T['MS2'][1],'gnd'); s.dot(395,T['GND'][1],'gnd')
s.wire([(395,T['GND'][1]),(395,T['GND'][1]+12)],'gnd'); s.gnd(395,T['GND'][1]+12)
s.text(388,T['MS1'][1]-4,'1/8 paso',10,'end',italic=True)
s.wire([T['VIO'],(375,T['VIO'][1])],'3v3'); s.text(371,T['VIO'][1]+4,'+3V3',10.5,'end',700,C['3v3'])
yv=T['VM'][1]
s.wire([T['VM'],(740,yv)],'12v'); s.dot(700,yv,'12v'); s.cap(700,yv,'100 µF/25 V','12v',True)
s.flag(740,yv,'12v')
s.wire([T['GND '],(610,T['GND '][1])],'gnd'); s.gndw(610,T['GND '][1],8) if False else None
s.text(614,T['GND '][1]+4,'GND',10.5,'start',700)
# motor
mx,my=860,T['1B'][1]+13
s.add(f'<circle cx="{mx}" cy="{my}" r="58" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.8"/>')
s.text(mx,my-4,'M',22,'middle',800); s.text(mx,my+16,'NEMA 17',12,'middle',700)
for k,dy,lab in (('1A',-30,'bobina A'),('1B',-30,None),('2A',30,'bobina B'),('2B',30,None)):
    x0,y0=T[k]; s.wire([(x0,y0),(mx-90,y0),(mx-90,my+dy*0.6+(0 if k in('1A','2A') else 8)),(mx-56,my+dy*0.6+(0 if k in('1A','2A') else 8))],'mot')
s.text(mx-110,T['1A'][1]+18,'bobina A',11,'end',600,C['mot']); s.text(mx-110,T['2A'][1]+18,'bobina B',11,'end',600,C['mot'])
s.note(620,T['2B'][1]+42,['Ajusta VREF a 1,0 V con el motor desconectado.','No conectes ni desconectes el motor con la fuente enchufada.','Cada bobina: los dos hilos que dan 1–3 Ω entre sí.'],11.5)
# reed
yr=E['GPIO39'][1]+60
s.wire([E['GPIO39'],(200,E['GPIO39'][1]),(200,yr+60)],'sig'); s.dot(200,yr+20,'sig')
s.res(200,yr+20,140,yr+20,'10 kΩ',lab_side=1) if False else None
s.wire([(200,yr+20),(250,yr+20)],'sig'); s.res(250,yr+20,250,yr-30,'10 kΩ'); s.pwr(250,yr-30,'3v3',8)
s.vswitch(200,yr+60,yr+120,'Reed de la tapa de la tolva'); s.wire([(200,yr+60),(200,yr+60)],'sig'); s.gndw(200,yr+120,10)
s.text(170,E['GPIO39'][1]+40,'HOPPER_REED',10.5,'end',600,C['sig'])
s.text(225,yr+148,'imán cerca (tapa cerrada) = 0 V',11)
sheets.append(('fase-5-dispensado','Fase 5 · Sinfín y reed de la tolva',
 'El TMC2209 recibe STEP, DIR y EN del ESP32 y mueve el NEMA 17 a 1/8 de paso (MS1 y MS2 a GND). Su potencia sale directamente del riel de 12 V con un condensador de 100 µF pegado al driver; la lógica va a 3,3 V. El reed de la tolva lleva el GPIO39 a GND cuando el imán está cerca.',s))

# ---------- 7. Tapa ----------
s=S(1100,500,'Tapa')
E=s.comp(30,60,130,'ESP32','DevKitC',R=['GPIO13','GPIO17','GPIO14','GPIO15','GPIO36','GPIO5'],pitch=30,top=40)
U=s.comp(520,40,150,'ULN2003','placa de driver',L=['IN1','IN2','IN3','IN4','+','−'],R=['motor'],top=46)
for g,i in (('GPIO13','IN1'),('GPIO17','IN2'),('GPIO14','IN3'),('GPIO15','IN4')):
    s.wire([E[g],(260+int(i[-1])*20,E[g][1]),(260+int(i[-1])*20,U[i][1]),U[i]],'sig')
s.text(210,E['GPIO13'][1]-6,'LID_IN1…IN4',10.5,'middle',600,C['sig'])
s.wire([U['+'],(480,U['+'][1])],'5v'); s.text(476,U['+'][1]+4,'+5V',10.5,'end',700,C['5v'])
s.cap(395,U['+'][1],'470 µF','5v',True,lab_side=-1) if False else None
s.wire([U['−'],(480,U['−'][1])],'gnd'); s.text(476,U['−'][1]+4,'GND',10.5,'end',700)
s.text(690,U['−'][1]+4,'470 µF entre + y −, cerca de la placa',11,'start',italic=True)
mx,my=900,U['motor'][1]+20
s.add(f'<polyline points="{U["motor"][0]},{U["motor"][1]} {mx-50},{U["motor"][1]} {mx-50},{my}" fill="none" stroke="{C["mot"]}" stroke-width="5"/>')
s.text(U['motor'][0]+20,U['motor'][1]-8,'conector blanco, 5 hilos',11,weight=600,color=C['mot'])
s.add(f'<circle cx="{mx}" cy="{my}" r="50" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.8"/>')
s.text(mx,my-2,'M',22,'middle',800); s.text(mx,my+16,'28BYJ-48',12,'middle',700)
for g,name,x in (('GPIO36','Final CERRADA (KW12)',400),('GPIO5','Final ABIERTA (KW12)',180)):
    y=E[g][1]
    s.wire([E[g],(x,y),(x,360)],'sig')
    s.dot(x,330,'sig'); s.wire([(x,330),(x+40,330)],'sig'); s.res(x+40,330,x+40,282,'10 kΩ'); s.pwr(x+40,282,'3v3',8)
    s.wire([(x,330),(x-40,330)],'sig'); s.cap(x-40,330,'100 nF','sig',lab_side=-1)
    s.vswitch(x,360,420,'NO ↔ COM',1); s.gndw(x,420,10)
    s.text(x,460,name,12,'middle',700)
s.note(660,330,['Pulsado: el GPIO lee 0 V.','GPIO36 es solo de entrada: necesita los 10 kΩ.','GPIO5 debe estar en alto al arrancar:','los 10 kΩ se encargan.','Al arrancar el motor puede dar un tirón (GPIO14).'],11.5)
sheets.append(('fase-7-tapa','Fase 7 · Tapa del plato',
 'Cuatro GPIO mueven el 28BYJ-48 a través de la placa ULN2003, alimentada a 5 V. Los dos finales de carrera KW12 llevan su GPIO a GND al pulsarse (contacto NO-COM), con pull-up de 10 kΩ y un condensador de 100 nF contra rebotes.',s))

# ---------- Vista general: señales ----------
s=S(1180,560,'Señales')
left=[('RDM6300','lector RFID · fase 2',[('16','RF_RX','TX (divisor)','sig')]),
      ('HX711','báscula · fase 3',[('32','HX_DT','DT','sig'),('33','HX_SCK','SCK','sig')]),
      ('Bus I²C','VL53L0X ×2 + DS3231 · fase 4',[('21','SDA','SDA','i2c'),('22','SCL','SCL','i2c'),('18','XSHUT1','XSHUT presencia','sig'),('19','XSHUT2','XSHUT nivel','sig')]),
      ('Interfaz','LEDs, zumbador, botones · fase 1',[('23','LED_DIN','U1 → LEDs','sig'),('4','BUZ','Q1 → zumbador','sig'),('34','BTN_FEED','botón RACIÓN','sig'),('35','BTN_SET','botón SET','sig')])]
right=[('TMC2209','sinfín (NEMA 17) · fase 5',[('26','STEP','STEP','sig'),('25','DIR','DIR','sig'),('27','EN','EN','sig')]),
       ('Reed','tapa de la tolva · fase 5',[('39','HOPPER_REED','reed','sig')]),
       ('ULN2003','tapa (28BYJ-48) · fase 7',[('13','LID_IN1','IN1','mot'),('17','LID_IN2','IN2','mot'),('14','LID_IN3','IN3','mot'),('15','LID_IN4','IN4','mot')]),
       ('Finales','de carrera de la tapa · fase 7',[('36','LID_CLOSED','CERRADA','sig'),('5','LID_OPEN','ABIERTA','sig')])]
pitch=30; gap=22
def place(groups):
    rows=[]; y=0
    for g in groups:
        rows.append((g,y)); y+=len(g[2])*pitch+gap
    return rows,y
lr,lh=place(left); rr,rh=place(right)
H=max(lh,rh); y0=70
ex,ew=500,180
Lp=[]; Rp=[]
for g,yy in lr:
    for i,p in enumerate(g[2]): Lp.append((p,y0+40+yy+i*pitch))
for g,yy in rr:
    for i,p in enumerate(g[2]): Rp.append((p,y0+40+yy+i*pitch))
s.add(f'<rect x="{ex}" y="{y0}" width="{ew}" height="{H+40}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.8"/>')
s.text(ex+ew/2,y0+24,'ESP32-DevKitC',15,'middle',800)
for (p,y) in Lp:
    g,net,mp,kind=p
    s.text(ex+8,y+4,'GPIO'+g,12,weight=600)
    s.wire([(ex,y),(330,y)],kind); s.text(ex-10,y-5,net,10.5,'end',600,C[kind])
for (p,y) in Rp:
    g,net,mp,kind=p
    s.text(ex+ew-8,y+4,'GPIO'+g,12,'end',600)
    s.wire([(ex+ew,y),(850,y)],kind); s.text(ex+ew+10,y-5,net,10.5,'start',600,C[kind])
for g,yy in lr:
    top=y0+40+yy-20; h=len(g[2])*pitch+10
    s.add(f'<rect x="40" y="{top}" width="290" height="{max(h,44)}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.6"/>')
    s.text(52,top+17,g[0],13,weight=700); s.text(52,top+32,g[1],10.5)
    for i,p in enumerate(g[2]): s.text(322,y0+40+yy+i*pitch+4,p[2],11,'end')
for g,yy in rr:
    top=y0+40+yy-20; h=len(g[2])*pitch+10
    s.add(f'<rect x="850" y="{top}" width="290" height="{max(h,44)}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.6"/>')
    s.text(1128,top+17,g[0],13,'end',700); s.text(1128,top+32,g[1],10.5,'end')
    for i,p in enumerate(g[2]): s.text(858,y0+40+yy+i*pitch+4,p[2],11)
s.h=y0+H+80
s.text(40,40,'Cada línea es un cable del ESP32 a un módulo. Libres: GPIO2 y GPIO12 (solo como salidas).',12)
sheets.append(('general-senales','Vista general · señales del ESP32',
 'Los 21 GPIO que usa el comedero, agrupados por módulo y fase. Coincide con docs/hardware/pines.md y firmware/include/pines.h.',s))

# ---------- Vista general: alimentación ----------
s=S(1180,470,'Árbol de alimentación')
def node(x,y,w,t,sub,net):
    c=C[net]
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="6" fill="{c}" fill-opacity="0.10" stroke="{c}" stroke-width="1.8"/>')
    s.text(x+w/2,y+20,t,13,'middle',700); s.text(x+w/2,y+36,sub,10.5,'middle')
def load(x,y,t,sub=''):
    s.add(f'<rect x="{x}" y="{y}" width="230" height="40" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.4"/>')
    s.text(x+10,y+17,t,12.5,weight=600); 
    if sub: s.text(x+10,y+32,sub,10.5)
node(30,60,150,'Fuente 12 V / 3 A','J1 → F1 → D1 → C1','12v')
node(260,60,150,'+12V','regleta, cable 20 AWG','12v')
s.wire([(180,83),(260,83)],'12v',w=3)
load(490,30,'TMC2209 VM → NEMA 17','~0,7 A al girar · fase 5')
s.wire([(410,83),(450,83),(450,50),(490,50)],'12v',w=3)
node(490,110,150,'Buck 12 → 5 V','5,05 V, ≥3 A','5v')
s.wire([(450,83),(450,133),(490,133)],'12v',w=3)
node(700,110,120,'+5V','riel superior de A','5v')
s.wire([(640,133),(700,133)],'5v',w=3)
loads5=[('ESP32 pin 5V','solo sin USB · ~250 mA con Wi-Fi'),('ULN2003 + 28BYJ-48','~250 mA al mover · fase 7'),('WS2812B ×3 + 74AHCT125','~60 mA · fase 1'),('Zumbador','~30 mA · fase 1')]
for i,(t,sub) in enumerate(loads5):
    y=30+i*52; s.load=None
    load(900,y,t,sub); s.wire([(820,133),(860,133),(860,y+20),(900,y+20)],'5v',w=2.4)
node(700,250,120,'+5V_RF','filtro L1 + 220 µF','5vrf')
s.wire([(760,156),(760,250)],'5vrf',w=3)
load(900,253,'RDM6300','~50 mA · fase 2')
s.wire([(820,273),(900,273)],'5vrf',w=2.4)
node(490,330,150,'Regulador del ESP32','desde USB o desde 5V','3v3')
node(700,330,120,'+3V3','riel inferior de B','3v3')
s.wire([(640,353),(700,353)],'3v3',w=3)
s.wire([(565,156),(565,330)],'5v',w=2.4,dash=True)
s.text(575,250,'5V del ESP32',11,weight=600,color=C['5v'])
loads3=[('HX711','fase 3'),('VL53L0X ×2 + DS3231','fase 4'),('VIO del TMC2209 + pull-ups','fases 1–7')]
for i,(t,sub) in enumerate(loads3):
    y=320+i*48
    load(900,y,t,sub); s.wire([(820,353),(860,353),(860,y+20),(900,y+20)],'3v3',w=2.4)
s.note(30,170,['GND: una sola tierra para todo,','en estrella desde C1. Los GND de','los dos rieles de protoboard unidos.','','Los 12 V no pasan por la protoboard.','','Consumos aproximados: el total','queda muy por debajo de los 3 A','de la fuente.'],12)
sheets.append(('general-alimentacion','Vista general · árbol de alimentación',
 'De dónde sale la energía de cada módulo: el riel de 12 V alimenta solo el motor del sinfín y el buck; el 5 V, la lógica de 5 V y los motores pequeños; el 5 V filtrado, solo el lector; y el 3,3 V del regulador del ESP32, los sensores.',s))
