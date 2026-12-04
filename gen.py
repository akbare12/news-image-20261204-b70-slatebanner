#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import textwrap, math
W=H=1024
BG=(242,239,232); INK=(24,28,34); SLATE=(38,48,60); SLATE2=(58,72,88)
BRICK=(166,54,38); PAPER=(255,253,247); MUT=(92,98,106); LINE=(196,190,178)
GOLD=(196,142,44); TEAL=(36,110,104)
def F(sz,b=False,serif=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if serif else ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p,sz)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def rect(x,y,w,h,fill,outline=None,wd=1): d.rectangle([x,y,x+w,y+h],fill=fill,outline=outline,width=wd)
def txt(x,y,s,sz=11,b=False,col=INK,serif=False,anchor=None): d.text((x,y),s,font=F(sz,b,serif),fill=col,anchor=anchor)
def wrap(s,font,mw):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=mw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def para(x,y,s,mw,sz=10,lh=13,col=INK,b=False,maxl=9):
    for i,ln in enumerate(wrap(s,F(sz,b),mw)[:maxl]): txt(x,y+i*lh,ln,sz,b,col)
    return y+min(len(wrap(s,F(sz,b),mw)),maxl)*lh
# header: masthead left
txt(14,8,"FRIDAY",44,True,INK,True)
txt(14,54,"4 DECEMBER 2026",27,True,BRICK,True)
txt(14,86,"41 verified stories  -  13 leads + 28 also",10,True,SLATE2)
rect(0,130,692,846,SLATE2)
# narrow dark slate banner centre-top
rect(438,10,332,92,SLATE)
rect(438,10,332,6,BRICK)
txt(452,22,"SLATE BANNER",19,True,(255,255,255),True)
txt(452,47,"WORLD BRIEFING  -  FRIDAY EDITION",9,True,(190,205,220))
txt(452,63,"Hormuz tankers: CLAIM, not verified",10,True,(255,214,170))
txt(452,79,"Papua toll announced Fri; unrest 1-2 Dec",9,False,(225,232,240))
# date check red quarantine right-top
rect(782,10,230,92,(255,244,240),BRICK,2)
txt(792,16,"DATE CHECK - NOT FRIDAY",11,True,BRICK)
para(792,33,"Thu 3 Dec, quarantined: Gonzalez return; Carney 2030 target; Kyiv mall attack; WMO El Nino; 1 Hormuz tanker claim; Houthi debris injuring 4.",210,8.5,11,INK,False,5)
# ticker
rect(0,108,W,22,BRICK)
txt(12,112,"TICKER  -6,000 US payrolls (Nov)  |  RBI repo 5.50% -> 6.00%  |  Bitcoin tested $50,000, about $51,100 Fri  |  Brent about $93  |  Gold about $3,735/oz",10,True,(255,255,255))
CARDS=[
(4,"GAZA - AID","'Disaster zones' in winter","Winter Emergency Committee Fri called displacement sites disaster zones, urged move to higher ground. 22,500 tents flooded/damaged was Thu figure.","Anadolu - ANTARA","REPORTED"),
(8,"INDIA - RATES","RBI hikes 50bp to 6.00%","Repo rate raised Fri 5.50% to 6.00%, MPC 5-1. Oct retail inflation 6.09%, above 6% cap; stance calibrated tightening.","RBI - Reuters","OFFICIAL"),
(6,"RUSSIA - UK/FRANCE","Transcript row escalates","UK envoy Nigel Casey Fri told Moscow Burnham-Macron transcript is fake; Paris summoned senior Russian official. Call alleged 16 Oct.","Reuters - AP","CONFIRMED"),
(1,"INDONESIA - PAPUA","62 dead in Papua, 2 Kendari","Police said Fri: 62 dead Papua + 2 Kendari = 64 series, 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest 1-2 Dec.","Reuters - AP","OFFICIAL"),
(5,"IRAN - HORMUZ","CLAIM: 3 tankers hit mines","IRGC claimed Fri 3 tankers hit mines overnight, burned: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified.","AP - Arab News","CLAIM"),
(7,"UNITED STATES - JOBS","Payrolls fall 6,000 in Nov","Released Fri: nonfarm payrolls -6,000 vs Reuters +90,000 expected. Jobless 4.1% to 4.0% as labour force shrank. Oct revised +144,000.","Reuters - BLS","OFFICIAL"),
(9,"MARKETS - CRYPTO","Bitcoin tests $50,000","Fri snapshot: tested $50,000, about $51,100, lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m Thu.","CoinDesk - Reuters","TODAY"),
(2,"RUSSIA - NUCLEAR","5 dead at Sarov centre","Five staff died Thu night 3 Dec, disclosed Fri. Gunpowder charge exploded itself at conventional ammo site; fire out, radiation normal.","Reuters - AP","OFFICIAL"),
(3,"UKRAINE - WAR","Sverdlov plant struck","Ukraine said it hit Sverdlov explosives plant, Dzerzhinsk, overnight into Fri; 53rd GRAU Arsenal also targeted; 2 industrial sites damaged.","Reuters - Ukr. General Staff","REPORTED"),
(10,"TECH - OPENAI","Revenue about $50bn/yr","WSJ Fri: annualised revenue to end-Nov about $50bn, flat ~2 months, nearly 20% under Q4 internal target. Nvidia fell about 4% early.","WSJ - Investopedia","REPORTED"),
(11,"SOUTH KOREA - COURTS","Yoon term cut 30 to 23 yrs","Seoul appeals court Fri cut Yoon Suk Yeol to 23 years in N. Korea drone / martial-law pretext case. Kim Yong-hyun 23, Yeo In-hyung 10.","Reuters - Yonhap","CONFIRMED"),
(12,"NORTH KOREA - SUB","8,700-ton nuclear sub","S. Korean military intel disclosed Fri: first nuclear-powered sub exterior, said 8,700 tons, in final build stage; reactor readiness unclear.","Reuters - Yonhap","REPORTED"),
(13,"SAUDI ARABIA - HOUTHI","Cruise missile intercepted","Saudi air defence Fri intercepted Houthi cruise missile toward Riyadh region, 2nd straight night. Debris injuring 4 was Thu, not Fri.","Al Jazeera - Gulf News/SPA","REPORTED"),
]
def scene(x,y,n):
    # small geometric scene, varies by card number
    cols=[BRICK,TEAL,GOLD,SLATE2]
    c=cols[n%4]
    d.ellipse([x,y,x+26,y+26],fill=c)
    txt(x+13,y+5,str(n),12,True,(255,255,255),anchor="ma")
    if n%3==0:
        d.polygon([(x+34,y+24),(x+48,y+4),(x+62,y+24)],outline=c,width=2)
        d.line([x+34,y+24,x+62,y+24],fill=c,width=2)
    elif n%3==1:
        for i,h in enumerate([8,14,20]): rect(x+36+i*10,y+24-h,7,h,c)
    else:
        d.arc([x+34,y+2,x+64,y+26],180,360,fill=c,width=3)
        d.line([x+34,y+24,x+64,y+24],fill=c,width=2)
def card(x,y,w,h,c,hero=False):
    n,kick,head,body,src,status=c
    rect(x,y,w,h,SLATE if hero else PAPER,LINE,1); rect(x,y,5,h,BRICK if n in(4,5,1) else GOLD)
    scene(x+10,y+7,n)
    txt(x+82,y+8,kick,8,True,(255,190,160) if hero else BRICK)
    txt(x+82,y+19,status,7.5,True,(150,220,205) if hero else TEAL)
    yy=para(x+10,y+38,head,w-20,13 if hero else 12.5,15,(255,255,255) if hero else INK,True,2)
    para(x+10,yy+2,body,w-20,10.5,14,(232,238,244) if hero else (45,50,58),False,5)
    txt(x+10,y+h-14,src,8,True,(190,205,220) if hero else MUT)
# hero row 4,8,6 in left/centre
for i,c in enumerate(CARDS[:3]): card(12+i*228,138,220,148,c,True)
# remaining 10, two columns
for i,c in enumerate(CARDS[3:]):
    card(12+(i%2)*340,294+(i//2)*137,332,129,c,hero=(i>=8))
ALSO=[
"14 OECD lifts world growth to 3.2% in 2026, 3.3% 2027-28 - OECD/Reuters",
"15 EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs - Reuters/MLex",
"16 Mercosur leaders in Montevideo amid Milei-Lula tension - Reuters/CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, HK - AP/BBC",
"18 Ethiopia amended constitution effective 8 Dec; approved Thu - Abay/Fana",
"19 Paris conf.: ~40 nations on Russian shadow fleet - Reuters/Le Monde",
"20 Estonia FM: would close Baltic to Russia if EU/NATO attacked - DW",
"21 Kyiv mourning Fri; at times 700MW of 1,600MW needed - Reuters",
"22 4 Syrian officers' bodies in Damascus Fri; died Thu in Saudi - SANA/MEE",
"23 Trump: Putin not expected at Florida G20 14-15 Dec - AP/NY Post",
"24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs, $2.25m - Reuters/AP",
"25 Japan weighs ~Y70tn ($439bn) 5-yr defence vs Y43tn plan - Reuters",
"26 France to back EU Tesla assisted-driving authorisation, vote 15 Dec - Reuters",
"27 Six EU public banks plan at least EUR500m defence infra funds - Reuters",
"28 Tesla sends assisted-driving upgrade to some China models Fri - Reuters",
"29 Kioxia files US listing draft; buyback up to 25%, Y2.2tn - Reuters",
"30 AirAsia carbon surcharge RM2-RM15 intl from 15 Jan - Reuters/AFP",
"31 Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 - HBL",
"32 STOXX 600 -0.25% to 654.91 at 08:00 GMT, after 6 up sessions - Reuters",
"33 Brent about $93, gold about $3,735/oz Fri snapshot - Moneycontrol/HBL",
"34 Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 - BBC/F1i",
"35 Real Madrid extend captain Valverde to 30 June 2031 - RM/Reuters",
"36 Andhra 204/5 beat Punjab 203/8, first Syed Mushtaq final - IANS",
"37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain - Reuters",
"38 Capt. Amarinder Singh quits BJP, returns to Congress - HBL",
"39 Esther Wanja Muthoni back in Kenya with baby Fri - People Daily",
"40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomons, 10km - USGS",
"41 Baroda 167/3 beat Vidarbha 162 by 7 wkts; final vs Andhra Sun - HW",
]
rect(696,138,316,610,SLATE,SLATE,1); rect(696,138,316,24,BRICK)
txt(706,143,"ALSO TODAY  14-41",12,True,(255,255,255))
y=168
for s in ALSO:
    ls=wrap(s,F(8),298)[:2]
    for j,ln in enumerate(ls): txt(706,y+j*9,ln,8,False,(238,242,246))
    y+=max(15,len(ls)*9+3)
    d.line([706,y-3,1002,y-3],fill=(84,100,118),width=1)
# map right-bottom, large
mx,my,mw,mh=696,754,316,154
rect(mx,my,mw,mh,(214,228,232),SLATE2,2)
txt(mx+10,my+6,"PIN MAP - WHERE IT HAPPENED",10,True,SLATE)
# stylised continents
for poly in [[(716,800),(772,778),(812,794),(794,832),(740,836),(720,818)],[(786,838),(818,834),(826,872),(800,892),(786,864)],[(830,782),(900,770),(966,786),(982,828),(916,848),(850,832),(836,806)],[(896,858),(954,854),(980,878),(938,898),(900,882)]]:
    d.polygon(poly,fill=(168,190,160),outline=(110,140,110))
pins=[(742,814,"1"),(812,794,"4"),(840,786,"3"),(854,806,"5"),(878,822,"8"),(906,798,"11"),(926,786,"12"),(734,786,"7"),(956,872,"40"),(800,824,"13")]
for px,py,lab in pins:
    d.ellipse([px-8,py-8,px+8,py+8],fill=BRICK,outline=(255,255,255),width=1)
    txt(px,py-5,lab,7.5,True,(255,255,255),anchor="ma")
txt(mx+10,my+mh-18,"Pins = lead numbers. Schematic, not to scale.",8,True,SLATE)
# number strip below map
nums=[("-6,000","US Nov payrolls"),("6.00%","RBI repo"),("$51,100","BTC Fri approx"),("64","Papua+Kendari toll")]
for i,(v,l) in enumerate(nums):
    x=696+i*80; rect(x,914,76,50,SLATE if i%2==0 else BRICK)
    txt(x+38,920,v,12,True,(255,255,255),anchor="ma"); txt(x+38,940,l,7,True,(240,240,240),anchor="ma")
# timeline footer
rect(0,976,W,48,INK)
txt(12,981,"TIMELINE (UTC/GMT)  08:00 STOXX 600 -0.25%  |  09:30 EST Bolton sentencing hearing  |  12:47 UTC M5.3 Solomon Islands  |  Fri snapshots: BTC, Brent, gold",9.5,True,(255,255,255))
txt(12,998,"Sources on every card. CLAIM = unverified. Thu 3 Dec items quarantined in DATE CHECK, not shown as Friday news.",9,False,(200,208,218))
img.save("entry.png")
print("entry.png",img.size)
