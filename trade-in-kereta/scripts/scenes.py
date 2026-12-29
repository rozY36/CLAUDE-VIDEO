"""The 50 scenes. sc(id, start in the raw voice, transition, svg, js, sounds, top=drawn over the vignette, not moved by the camera)"""
from kit3 import *
S=[]
def sc(id,t,tr,svg,js='',fx=(),top=''): S.append(dict(id=id,t=t,tr=tr,svg=svg,js=js,fx=list(fx),top=top))
YEL='#f4c21f';BLU='#2d6fd2';RED='#d8232f';SIL='#c9d0da';WHT='#f5f7fa';BLK='#26242c'
KEY=KEYS()

sc('s01',0,'cut',bg('s01','hw','sunset',clouds='sunset')+car('c1a',255,1300,'myvi',YEL,.92,1)+car('c1b',850,1300,'alphard',BLK,.92)+title('t1a',540,300,'TRADE-IN',250,'#ffd22e',40)+title('t1b',540,500,'KERETA?',190,'#fff',34)+SWAP('sw1',540,712,.86)+person('p1',540,1850,.98,**ROZY,faces=('talk',)),
'''drive("c1a", 0, -190, 1.1, 1.4); drive("c1b", 0, 190, 1.1, 1.4); lamp("c1b", 0.7); talk("p1", 0, B); pose("p1", { al: 40, fl: 60, ar: 40, fr: 60 });
wag("p1", "fl", 0, B, 60, 85, 0.24); wag("p1", "fr", 0.1, B, 60, 88, 0.26); wag("p1", "head", 0, B, -4, 4, 0.4);
slam("#t1a", @1.24); shk(S, @1.24, 30); slam("#t1b", @1.75); shk(S, @1.75, 18); pop("#sw1", @1.4); to("#sw1", @1.5, { rotation: 360 }, 0.9, "power2.inOut");''',
[('vroom',0,.3),('impact-bass-1',1.24,.6),('impact-bass-1',1.75,.45),('pop',1.45,.4)])

sc('s02',2.42,'zoom',bg('s02','meadow','dawn')+at('bb2',540,560,spr('dream',(-520,-400,1040,1000),res=1.1))+at('m2',540,690,car('c2a',0,0,'myvi',YEL,1.05,1))+at('v2',540,700,car('c2b',0,0,'alphard',WHT,1.0,1))+at('pf2',540,590,burst('#ffd22e','#fff',12,300))+person('p2',300,2500,1.75,skin='#c98a5e',shirt='#7a4fc0',hair='short',faces=('think','grin')),
'''pop("#bb2", @2.5, 0.4); pop("#m2", @2.75); osc("#m2", @3.1, @4.3, { y: -16 }, 0.4); osc("#bb2", @2.9, B, { y: 12 }, 0.8);
poof("pf2", @4.36); show("#m2", @4.45, 0); show("#v2", 0, 0); show("#v2", @4.45); tl.fromTo("#v2", { scale: 0.6 }, { scale: 1, duration: 0.4, ease: "elastic.out(1,.5)", immediateRender: false }, @4.45); lamp("c2b", @4.75); face("p2", "grin", @4.45); wag("p2", "head", @4.5, B, -6, 6, 0.25); mv("p2", @4.45, { al: 150, ar: 150 }); osc("#v2", @4.95, B, { y: -14 }, 0.4);''',
[('pop',2.5,.4),('pop',2.75,.35),('sparkle',4.4,.5),('chime',4.45,.35)])

sc('s03',5.8,'punch',bg('s03','city','night',clouds='night')+bank('b3',650,1290,1.3)+at('lt3',820,150,P('M0 0 L-80 210 H-10 L-60 420 L110 150 H34 L90 0Z','#fff6b0',10))+person('p3',250,2260,1.42,skin='#c98a5e',shirt='#7a4fc0',hair='short',faces=('grin','shock'))+title('t3',540,240,'HAKIKATNYA...',178,'#ff4438',32,-4),
'''gsap.set("#s03-sh", { x: 0 }); show("#lt3", 0, 0); show("#lt3", @6.2); show("#lt3", @6.32, 0); show("#lt3", @6.4); show("#lt3", @6.5, 0); flash(@6.2, 0.7); slam("#t3", @6.2); shk(S, @6.2, 34); face("p3", "shock", @6.2); show("#b3-eyes", @6.2); cam(S, @6.2, 540, 900, 1.06, 0.7); wag("p3", "head", @6.25, B, -3, 3, 0.07); pose("p3", { al: 20, ar: 20 }); mv("p3", @6.22, { al: 60, fl: -150, ar: 60, fr: -150 });''',
[('scratch',5.82,.55),('thunder',6.2,.6),('impact-bass-2',6.2,.6)])

sc('s04',7.0,'whip',bg('s04','city','day',clouds='day')+bank('b4',640,1200,1.12)+at('lp4',250,560,paper('LO@N',330,430,5),1,-5)+stamp('st4',262,590,'TUTUP','#d3202a',120)+pill('tp4',640,300,'TOP UP',130,'#35c759','#fff',-3)+''.join(at(f'cn4{i}',330,1180,coin(46),op=0).replace('class="j"','class="j cn4"') for i in range(9))+person('p4',215,1720,.98,skin='#c98a5e',shirt='#7a4fc0',hair='short',faces=('sad','shock')),
'''stream("cn4", @7.4, @9.0, 310, -90, 420, 0.5); pose("p4", { al: 15, ar: 40, fr: 50 }); wag("p4", "ar", @7.4, @9.0, 50, 95, 0.16); slam("#tp4", @7.55); shk(S, @7.55); inn("#lp4", @8.3, { y: -900, rotation: -40 }, 0.35); slam("#st4", @8.8); shk(S, @8.8, 26); osc("#b4-roof", @7.7, @9.1, { y: -16 }, 0.13); face("p4", "shock", @8.8); osc("#tp4", @7.8, B, { scale: 1.06 }, 0.3);''',
[('impact-bass-1',7.55,.5),('coin',7.75,.4),('coin',8.1,.38),('coin',8.45,.36),('stamp',8.8,.9),('kaching',9.1,.45)])

sc('s05',11.1,'iris',bg('s05','showroom','day')+car('c5a',170,1330,'civic',RED,.8,1)+car('c5b',900,1330,'stepwgn',WHT,.8)+sign('sg5',540,430,'TRADE-IN',sz=170)+tick('tk5',850,560,.75)+person('p5',540,1800,1.05,**ROZY,faces=('talk','grin')),
'''talk("p5", A, B); pose("p5", { al: 20, fl: 10, ar: 20, fr: 10 }); drop("#sg5", @11.75, 1100); mv("p5", @11.8, { al: 125, fl: 25, ar: 125, fr: 25 }); osc("#sg5", @12.4, B, { rotation: 2.5 }, 0.3); slam("#tk5", @12.84); shk(S, @12.84); face("p5", "grin", @13.05); wag("p5", "head", A, B, -5, 5, 0.35); lamp("c5b", @12.84);''',
[('impact-bass-1',11.95,.45),('chime',12.84,.45),('pop',12.84,.4)])

ROW=lambda i,t: at(f'r6{i}',540,650+i*190,SL(-370,-72,740,144,'#ffffff',30)+C(-292,0,46,'#d3202a',8)+T(-292,28,82,'!','#fff',0)+T(-214,30,84,t,K,0,a='start'))
sc('s06',13.36,'up',bg('s06','desk')+at('cb6',540,860,spr('clip',(-480,-720,960,1400),res=1.1))+title('t6',540,470,'KENA TAHU DULU',112,'#d3202a',0)+ROW(0,'HUTANG B@NK')+ROW(1,'NILAI KERETA')+ROW(2,'KONDISI KERETA'),
'''inn("#cb6", A, { y: 500, rotation: 12 }, 0.4); inn("#t6", A + 0.12, { scale: 0.4, opacity: 0 }, 0.3); inn("#r60", @14.02, { x: -1100 }, 0.32); inn("#r61", @14.5, { x: 1100 }, 0.32); inn("#r62", @15.1, { x: -1100 }, 0.32); osc("#t6", @15.5, B, { scale: 1.1 }, 0.16); shk(S, @15.7, 16);''',
[('pop',14.1,.45),('pop',14.6,.45),('pop',15.2,.45),('error',15.7,.55)])

def brd(id,x,y,t1,t2,c): return at(id,x,y,spr('brd',(-240,-190,480,600),t1,t2,c,1 if x>540 else -1))
sc('s07',16.55,'whip',bg('s07','cross',clouds='day')+brd('bl7',262,850,'KEDAI','ROZY',RED)+brd('br7',818,850,'TEMPAT','LAIN','#3f6fae')+at('q7',540,420,words('?',420,'#ffd22e'))+front('f7',540,1840,'civic',YEL,1.15),
'''pop("#q7", @16.7); osc("#q7", @17.0, B, { rotation: 14 }, 0.35); to("#f7", @17.0, { x: -90, rotation: -4 }, 0.4, "sine.inOut"); to("#f7", @17.6, { x: 90, rotation: 4 }, 0.5, "sine.inOut"); to("#f7", @18.3, { x: -110, rotation: -4 }, 0.4, "sine.inOut"); to("#f7", @19.2, { x: 110, rotation: 4 }, 0.4, "sine.inOut"); tl.to(".f7-l", { opacity: 1, duration: 0.1 }, @17.2);
drop("#bl7", @18.2, 1200, 0.45); drop("#br7", @19.2, 1200, 0.45); osc("#bl7", @18.75, B, { rotation: 3 }, 0.25);''',
[('horn',17.2,.3),('impact-bass-1',18.35,.5),('impact-bass-1',19.35,.45)])

def contoh(n,t,idp,who,tnum,x):
    sc(n,t,'iris',bg(n,'stage')+beams(n)+at(n+'r',540,760,burst('#ffd22e','#fff1a8',18,420))+title(n+'a',540,470,'CONTOH',210,'#fff',36)+at(n+'b',540,850,words(tnum,560,'#ff3b30'))+crowd(1960),
f'''["0","1","2"].forEach((k, i) => tl.fromTo("#{n}-sp" + k, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06 }}, A + 0.05 + i * 0.09)); osc("#{n}-sp0", A, B, {{ x: 120 }}, 0.6); osc("#{n}-sp2", A, B, {{ x: -120 }}, 0.6); pop("#{n}r", A + 0.1); to("#{n}r", A + 0.5, {{ rotation: 40 }}, B - A - 0.5, "none"); slam("#{n}a", @{x}); slam("#{n}b", @{x}+0.32); shk(S, @{x}+0.32, 36); osc("#{n}b", @{x}+0.55, B, {{ scale: 1.07 }}, 0.25);''',
[('impact-bass-2',x+.32,.7),('impact-bass-1',x,.4)])
contoh('s08',20.64,'',None,'1',21.2)

sc('s09',23.56,'whip',bg('s09','house',clouds='day')+car('c9',640,1360,'myvi',YEL,1.25)+title('n9',540,330,'ADIK JUN',190,'#5cc3ff',34)+pill('g9',700,590,'MYVI',120,'#ffd22e',K,4)+person('p9',235,1760,1.0,**JUN,faces=('smile','grin')),
'''inn("#p9", A, { x: -500 }, 0.4); slam("#n9", @23.7); drive("c9", @24.4, 1100, 0.7, 3); lamp("c9", @25.2); slam("#g9", @25.5); shk(S, @25.5, 14); pose("p9", { al: 12, ar: 12 }); mv("p9", @24.0, { al: 140, fl: 20 }); wag("p9", "fl", @24.1, @24.9, 10, 50, 0.14); mv("p9", @25.2, { al: 20, ar: 70, fr: 15 }); face("p9", "grin", @25.2);''',
[('pop',23.75,.4),('vroom',24.4,.35),('horn',25.5,.3)])

sc('s10',26.08,'zoom',split('#2f7fd6','#e8663a')+car('c10a',390,760,'myvi',YEL,1.15)+car('c10b',620,1260,'stepwgn',WHT,1.3)+pill('l10a',250,340,'MYVI',110)+pill('l10b',690,900,'HONDA STEPWGN',84,'#fff',K,-4)+SWAP('sw10',210,1010,.95),
'''drive("c10a", A, -900, 0.6, 3); pop("#l10a", @26.4); pop("#sw10", @26.5); to("#sw10", @26.6, { rotation: 360 }, 0.8, "power2.inOut"); drive("c10b", @27.2, 1200, 0.6, 3); lamp("c10b", @27.8); slam("#l10b", @28.0); shk(S, @28.0, 24); osc("#c10b", @28.2, B, { y: -10 }, 0.2);''',
[('pop',26.5,.4),('vroom',27.2,.45),('impact-bass-1',28.0,.5),('sparkle',28.1,.3)])

sc('s11',28.9,'whip',bg('s11','city','night',clouds='night')+bank('b11',780,1130,.92)+at('ch11',0,0,chain(550,1235,720,1230,6,46))+car('c11',310,1290,'myvi',YEL,1.02)+at('bl11',830,1180,ball(140))+tag('tg11',430,520,'RM40,000','HUTANG B@NK','#e5383b',1.35,480)+person('p11',150,1830,.0001,**JUN,faces=('sad',)),
'''show("#b11-eyes", @29.9); inn("#c11", A, { x: -700 }, 0.5, "power3.out"); drop("#bl11", @31.0, 1700, 0.5); shk(S, @31.18, 40); inn("#ch11", @31.25, { opacity: 0 }, 0.1); tl.to("#c11", { keyframes: { x: [0, 34, -10, 0], rotation: [0, -3, 1, 0] }, duration: 0.4 }, @31.2); to("#c11", @31.9, { x: -26 }, 0.3); to("#c11", @32.3, { x: 0 }, 0.12, "power4.in"); osc("#b11-roof", @31.9, B, { y: -14 }, 0.16);
drop("#tg11", @32.1, 1100, 0.45); cnt("#tg11-n", @32.35, 0.75, 0, 40000); bump("#tg11", @33.1); shk(S, @33.1, 26); cam(S, @32.1, 540, 860, 1.04, 0.6);''',
[('impact-bass-2',31.18,.8),('chain',31.25,.5),('typing',32.35,.5,.7),('impact-bass-1',33.1,.6)])

INSP=lambda i,x,y,t: at(f'{i}',x,y,SL(-150,-52,300,104,'#ffffff',30,36)+f'<g transform="translate(-86 2) scale(.24)">{spr("tick",(-210,-190,440,380),res=1.8)}</g>'+T(38,24,68,t,K,0))
def inspect(n,t,m,col,x,extra=''):
    return bg('s'+n,'workshop')+f'<g transform="translate(540 1290)">{spr("lift",(-420,-20,840,400))}</g>'+car('c'+n,540,1290,m,col,1.45)
sc('s12',35.12,'up',inspect('12',35,'myvi',YEL,0)+INSP('i12a',220,560,'BODY')+INSP('i12b',540,440,'ENJIN')+INSP('i12c',860,560,'TAYAR')+title('t12',540,250,'INSPECT',170,'#ffd22e',30)+at('mg12',540,1040,magnifier(170)),
'''inn("#c12", A, { y: 700 }, 0.5, "power3.out"); slam("#t12", @36.1); inn("#mg12", @35.7, { x: 900, y: -600 }, 0.35, "power3.out"); to("#mg12", @36.1, { x: -300, y: 60 }, 0.45, "power2.inOut"); pop("#i12a", @36.45, 0.25); to("#mg12", @36.65, { x: 20, y: -100 }, 0.35, "power2.inOut"); pop("#i12b", @36.95, 0.25); to("#mg12", @37.1, { x: 290, y: 80 }, 0.35, "power2.inOut"); pop("#i12c", @37.4, 0.25);''',
[('riser2',35.2,.25),('ping',36.45,.35),('ping',36.95,.35),('ping',37.4,.35)])

NEEDL=lambda id,x,y: f'<g transform="translate({x} {y})">'+spr('gauge',(-350,-350,700,490))+f'<g id="{id}" class="j">'+spr('needle',(-50,-280,100,330),260,'#2b1117')+'</g></g>'
sc('s13',37.72,'zoom',bg('s13','workshop')+NEEDL('nd13',540,560)+car('c13',540,1310,'myvi',YEL,1.35)+tag('tg13',540,880,'RM34,000','HARGA TRADE-IN','#35c759',1.55,470),
'''gsap.set("#nd13", { rotation: -80 }); to("#nd13", @38.4, { rotation: 70 }, 0.7, "power2.inOut"); to("#nd13", @39.3, { rotation: -50 }, 0.5, "power2.inOut"); to("#nd13", @40.0, { rotation: 24 }, 0.8, "elastic.out(1,.4)"); osc("#nd13", @41.0, B, { rotation: 20 }, 0.15); inn("#c13", A, { x: 900 }, 0.45, "power3.out"); cam0(S, 540, 820, 1.06);
drop("#tg13", @41.5, 1500, 0.5); cnt("#tg13-n", @41.8, 1.0, 10000, 34000); cam(S, @41.4, 540, 960, 1, 0.5); bump("#tg13", @42.85); shk(S, @42.85, 28); osc("#c13", @42.9, B, { y: -12 }, 0.12);''',
[('tick',38.5,.4),('tick',38.7,.4),('tick',38.9,.4),('slide',40.0,.25),('typing',41.8,.5,.9),('kaching',42.85,.55),('impact-bass-1',42.85,.45)])

sc('s14',43.22,'punch',rays('ry14','#ffb400','#ffd22e',540,820,floor=1190)+at('rd14',0,0,rays('ry14b','#c3161f','#e5383b',540,820,floor=1190),op=0)+car('c14',640,1330,'stepwgn',WHT,1.25)+title('t14',540,300,'BOLEH TUKAR',170,'#fff',32)+title('t14b',540,480,'TERUS?',210,'#fff',36)+person('p14',230,1800,1.08,**JUN,faces=('grin','shock'),held_r='<g transform="translate(0 170)">'+KEY+'</g>')+cross('x14',560,880,1.9)+title('t14c',540,300,'TAK BOLEH!',220,'#fff',40),
'''to("#ry14", A, { rotation: 30 }, B - A, "none"); to("#ry14b", A, { rotation: -30 }, B - A, "none"); show("#t14c", 0, 0); pose("p14", { al: 20, ar: 105, fr: 10 }); wag("p14", "ar", A, @44.9, 100, 118, 0.18); wag("p14", "head", A, @44.9, -6, 6, 0.24); slam("#t14", @44.04); slam("#t14b", @44.62);
show("#rd14", @45.08); flash(@45.08, 0.9, 0.2); slam("#x14", @45.08); shk(S, @45.08, 60); show("#t14", @45.08, 0); show("#t14b", @45.08, 0); show("#t14c", @45.08); tl.fromTo("#t14c", { scale: 1.5 }, { scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }, @45.08); face("p14", "shock", @45.08); tl.to("#p14", { x: 0, rotation: -8, duration: 0.2, ease: "power4.out" }, @45.1); mv("p14", @45.1, { al: 110, ar: 120, fr: 40 }, 0.2);''',
[('pop',44.05,.4),('pop',44.62,.4),('error',45.08,1.1),('impact-bass-2',45.08,.9)])

PAN=lambda id,x,inner: at(id,x,0,spr('pan',(-210,-10,420,440))+f'<g transform="translate(0 300)">{inner}</g>')
def scale(sid,l,r): return f'<g transform="translate(540 520)">'+spr('post',(-210,-10,420,860))+f'<g id="{sid}bm" class="j">'+spr('beam',(-360,-90,720,130))+'</g><g>'+PAN(sid+'pl',-320,l)+PAN(sid+'pr',320,r)+'</g></g>'
sc('s15',47.36,'whip',bg('s15','city','night',clouds='night')+scale('k15',f'<g transform="translate(0 -122)">{ball(128)}</g>',car('c15',0,0,'myvi',YEL,.62))+title('l15',262,330,'RM40,000',100,'#ff5a4a',24)+title('r15',818,330,'RM34,000',100,'#5fe07a',24)+person('p15',540,1800,.92,**JUN,faces=('think','sad')),
'''gsap.set(["#k15pl", "#k15pr"], { y: 0 }); drop("#k15pr", A + 0.1, 900, 0.4); drop("#k15pl", @49.0, 1500, 0.35); const t = @49.35; tl.to("#k15bm", { rotation: -13, duration: 0.7, ease: "elastic.out(1,.45)" }, t); tl.to("#k15pl", { y: 74, duration: 0.7, ease: "elastic.out(1,.45)" }, t + 0.01); tl.to("#k15pr", { y: -74, duration: 0.7, ease: "elastic.out(1,.45)" }, t + 0.01); shk(S, t, 34);
pop("#r15", @48.0); slam("#l15", @50.4); shk(S, @50.4, 20); face("p15", "sad", t); mv("p15", t, { al: 40, fl: -140, ar: 40, fr: -140 }); wag("p15", "head", t + 0.3, B, -8, 8, 0.2);''',
[('pop',48.0,.4),('impact-bass-2',49.35,.7),('chain',49.4,.35),('impact-bass-1',50.4,.45)])

EQ=lambda id,y,t,lb,c: at(id,540,y,SL(-400,-84,800,168,'#ffffff',36)+T(-364,26,66,lb,K,0,a='start')+T(368,42,122,t,c,0,a='end',id=id+'n'))
sc('s16',51.3,'zoom',rays('ry16','#13505b','#1a6674',540,800)+EQ('e16a',310,'RM40,000','HUTANG','#d3202a')+EQ('e16b',510,'RM34,000','− KERETA','#1f9a4f')+at('ln16',540,630,SL(-420,-14,840,28,'#ffffff',12,30))+at('rs16',540,950,burst('#ffd22e','#fff1a8',16,460)+T(0,-60,86,'KENA TAMBAH',K,0)+T(0,120,230,'RM6,000','#d3202a',34,'#fff',id='rs16n'))+rain('mn16',coin(40),12,3),
'''to("#ry16", A, { rotation: 40 }, B - A, "none"); inn("#e16a", @52.14, { x: -1100 }, 0.35); inn("#e16b", @52.9, { x: 1100 }, 0.35); inn("#ln16", @53.5, { scaleX: 0 }, 0.3, "power3.out"); pop("#rs16", @54.0, 0.4); cnt("#rs16n", @54.1, 1.2, 0, 6000); bump("#rs16", @55.46); shk(S, @55.46, 40); flash(@55.46, 0.5); $$(".mn16").forEach((e) => tl.set(e, { y: -400 }, 0)); fall("mn16", @55.5, B, 1.2, 500); osc("#rs16", @55.7, B, { rotation: 3 }, 0.14);''',
[('pop',52.2,.4),('pop',52.95,.4),('typing',54.1,.5,1.0),('impact-bass-2',55.46,.7),('kaching',55.5,.4)])

sc('s17',56.12,'whip',bg('s17','city','day',clouds='day')+bank('b17',690,1200,1.05)+''.join(at(f'n17{i}',270,1130,note(130),op=0).replace('class="j"','class="j n17"') for i in range(10))+person('p17',210,1740,1.0,**JUN,faces=('sad',))+at('lp17',300,560,paper('LO@N MYVI',400,460,5),1,-4)+stamp('st17',300,600,'TUTUP','#1f9a4f',130),
'''stream("n17", A, @57.6, 420, -60, 380, 0.45); pose("p17", { al: 20, ar: 60, fr: 40 }); wag("p17", "ar", A, B, 60, 100, 0.13); inn("#lp17", @56.5, { y: -900, rotation: 30 }, 0.32); slam("#st17", @57.1); shk(S, @57.1, 28); osc("#b17-roof", A, B, { y: -14 }, 0.12);''',
[('coin',56.2,.3),('coin',56.5,.3),('stamp',57.1,.9),('coin',57.4,.3)])

RAIND=''.join(P(f'M{(i*173)%1200-40} {(i*317)%1500} l-26 90','none',6,'#a9c6ea','opacity=".6"') for i in range(34))
sc('s18',57.85,'zoom',bg('s18','city','night',clouds='night')+at('rn18',0,0,RAIND)+person('p18',540,2310,1.55,**{**JUN,'txt':''},faces=('sad','shock'))+''.join(at(f'w18{i}',x,y,WING(),s,r) for i,(x,y,s,r) in enumerate(((240,560,1.1,-12),(840,480,1.2,10),(540,320,1.0,0),(900,800,.9,18))))+title('t18',540,230,'ADUHHH!',250,'#ffd22e',42,-5),
'''tl.fromTo("#rn18", { y: -300, x: 60 }, { y: 200, x: -80, duration: 0.45, repeat: Math.ceil((B - A) / 0.45), ease: "none" }, A); slam("#t18", @57.95); to("#t18", @59.2, { y: -500, opacity: 0 }, 0.3, "power3.in"); pose("p18", { al: 30, fl: -150, ar: 30, fr: -150 }); wag("p18", "head", A, B, -9, 9, 0.34); face("p18", "shock", @59.48); face("p18", "sad", @60.3);
["#w180", "#w181", "#w182", "#w183"].forEach((w, i) => { inn(w, @59.3 + i * 0.12, { y: 700, opacity: 0 }, 0.4, "power2.out"); osc(w, @59.9 + i * 0.12, @60.9, { y: -36, rotation: i % 2 ? 10 : -10 }, 0.2); tl.to(w, { x: i % 2 ? 700 : -700, y: -900, duration: 0.6, ease: "power2.in" }, @60.95 + i * 0.07); }); cam(S, @60.6, 540, 1000, 1.08, 0.8);''',
[('slide',57.9,.4),('thunder',57.9,.25),('whoosh',59.4,.3),('whoosh',61.0,.4)])

contoh('s19',62.88,'',None,'2',63.2)

sc('s20',64.16,'whip',split('#1f9a63','#28344f')+car('c20a',590,790,'bezza',BLU,1.15)+car('c20b',560,1270,'civic',RED,1.35)+title('n20',590,240,'NAIM SUHAIMI',142,'#fff',28)+pill('l20a',760,470,'BEZZA',100)+pill('l20b',750,940,'CIVIC FL1',110,'#fff',K,-4)+SWAP('sw20',190,1010,.9)+person('p20',160,900,.56,**NAIM,faces=('smile','grin')),
'''slam("#n20", @64.35); inn("#p20", @64.2, { x: -400 }, 0.35); pose("p20", { al: 10, ar: 10 }); mv("p20", @64.6, { al: 140 }); wag("p20", "fl", @64.7, @65.5, 0, 40, 0.14); mv("p20", @65.8, { al: 14, ar: 80 }); drive("c20a", @65.7, 1000, 0.6, 3); slam("#l20a", @66.45); pop("#sw20", @66.9); to("#sw20", @67.0, { rotation: 360 }, 0.7, "power2.inOut"); drive("c20b", @67.3, 1200, 0.5, 3); lamp("c20b", @67.8); slam("#l20b", @67.95); shk(S, @67.95, 30); face("p20", "grin", @67.8);''',
[('pop',64.4,.4),('vroom',65.7,.3),('pop',66.45,.4),('vroom',67.3,.5),('impact-bass-1',67.95,.55)])

sc('s21',68.56,'whipr',bg('s21','city','sunset',clouds='sunset')+bank('b21',780,1130,.9)+at('ch21',0,0,chain(570,1235,760,1240,6,40))+car('c21',310,1290,'bezza',BLU,.98)+at('bl21',850,1210,ball(104))+tag('tg21',430,520,'RM25,000','HUTANG B@NK','#e5383b',1.35,480),
'''inn("#c21", A, { x: -800 }, 0.5, "power3.out"); show("#b21-eyes", @70.9); drop("#bl21", @70.15, 1700, 0.5); inn("#ch21", @70.4, { opacity: 0 }, 0.1); shk(S, @70.35, 24); drop("#tg21", @71.0, 1100, 0.45); cnt("#tg21-n", @71.3, 0.85, 0, 25000); bump("#tg21", @72.2); shk(S, @72.2, 22); cam(S, @71.1, 540, 860, 1.04, 0.6);''',
[('impact-bass-1',70.35,.6),('chain',70.4,.4),('typing',71.3,.5,.8),('impact-bass-1',72.2,.5)])

sc('s22',73.15,'up',inspect('22',0,'bezza',BLU,0)+INSP('i22a',220,560,'BODY')+INSP('i22b',540,440,'ENJIN')+INSP('i22c',860,560,'TAYAR')+title('t22',540,250,'INSPECT',170,'#ffd22e',30)+at('mg22',540,1040,magnifier(170)),
'''inn("#c22", A, { y: 700 }, 0.45, "power3.out"); slam("#t22", @74.2); inn("#mg22", @73.7, { x: 900, y: -600 }, 0.3, "power3.out"); to("#mg22", @74.0, { x: -320, y: 60 }, 0.35, "power2.inOut"); pop("#i22a", @74.3, 0.2); to("#mg22", @74.4, { x: 20, y: -100 }, 0.3, "power2.inOut"); pop("#i22b", @74.7, 0.2); to("#mg22", @74.8, { x: 300, y: 80 }, 0.3, "power2.inOut"); pop("#i22c", @75.05, 0.2);''',
[('ping',74.3,.35),('ping',74.7,.35),('ping',75.05,.35)])

sc('s23',75.42,'zoom',rays('ry23','#157a45','#25a564',540,860,floor=1190)+car('c23',540,1290,'bezza',BLU,1.5)+tag('tg23',540,640,'RM32,000','KITA AMBIL','#ffd22e',1.75,470),
'''to("#ry23", A, { rotation: 40 }, B - A, "none"); drive("c23", A, 1200, 0.5, 3); drop("#tg23", @75.75, 1300, 0.45); cnt("#tg23-n", @76.1, 1.7, 5000, 32000); bump("#tg23", @78.0); shk(S, @78.0, 34); lamp("c23", @78.0); osc("#c23", @78.05, B, { y: -14 }, 0.11);''',
[('typing',76.6,.5,1.0),('kaching',78.0,.6),('impact-bass-1',78.0,.5)])

sc('s24',78.72,'whip',bg('s24','meadow','day',clouds='day')+f'<g transform="translate(300 1500)">{at("br24a",0,0,spr("bar",(-200,-815,400,850),380,760,"#2fc457"))}</g><g transform="translate(790 1500)">{at("br24b",0,0,spr("bar",(-200,-475,400,510),380,420,"#e5383b"))}</g>'+car('c24',300,740,'bezza',BLU,.72)+at('bl24',790,980,ball(98))+title('n24a',300,860,'RM32,000',94,'#fff',20)+title('l24a',300,960,'KERETA',76,'#eafff0',14)+title('n24b',790,1160,'RM25,000',94,'#fff',20)+title('l24b',790,1250,'HUTANG',76,'#ffe6e6',14)+title('t24',540,280,'LAGI TINGGI!',190,'#ffd22e',34,-3),
'''inn("#br24b", A + 0.05, { scaleY: 0 }, 0.35, "back.out(1.4)"); inn("#br24a", A + 0.2, { scaleY: 0 }, 0.7, "back.out(1.5)"); inn("#c24", A + 0.2, { y: 700 }, 0.7, "back.out(1.5)"); inn("#bl24", A + 0.05, { y: 400 }, 0.35); ["#n24a", "#l24a"].forEach((e) => pop(e, @79.5)); ["#n24b", "#l24b"].forEach((e) => pop(e, @80.3)); slam("#t24", @80.1); shk(S, @80.1, 26); osc("#c24", @80.3, B, { y: -30 }, 0.15);''',
[('riser2',78.75,.35),('impact-bass-1',80.1,.5),('chime',80.2,.4)])

CASH=lambda: '<g transform="translate(0 132)">'+stack(5,140)+'</g>'
sc('s25',82.5,'iris',bg('s25','meadow','dawn')+rain('mn25',note(110),14)+EQ('e25a',300,'RM32,000','KERETA','#1f9a4f')+EQ('e25b',500,'RM25,000','− HUTANG','#d3202a')+at('rs25',540,480,burst('#35c759','#d9ffe2',18,470)+T(0,-70,92,'DAPAT CASH',K,0)+T(0,110,230,'RM7,000','#1f9a4f',34,'#fff',id='rs25n'))+person('p25',540,1800,1.12,**NAIM,faces=('think','grin'),held_l=CASH(),held_r=CASH()),
'''inn("#e25a", @82.96, { x: -1100 }, 0.32); inn("#e25b", @83.4, { x: 1100 }, 0.32); ["#e25a", "#e25b"].forEach((e) => to(e, @84.7, { scale: 0.2, opacity: 0 }, 0.2, "power2.in")); pop("#rs25", @84.95, 0.45); cnt("#rs25n", @85.1, 1.1, 0, 7000); bump("#rs25", @86.3); shk(S, @86.3, 40); flash(@86.3, 0.5); face("p25", "grin", @84.95); pose("p25", { al: 12, ar: 12 }); mv("p25", @84.95, { al: 100, fl: 62, ar: 100, fr: 62 }); wag("p25", "al", @85.3, B, 92, 112, 0.18); wag("p25", "ar", @85.3, B, 112, 92, 0.18); wag("p25", "head", @85.0, B, -8, 8, 0.2); $$(".mn25").forEach((e) => tl.set(e, { y: -400 }, 0)); fall("mn25", @85.3, B, 1.5);''',
[('pop',83.0,.4),('pop',83.45,.4),('typing',85.1,.5,1.0),('kaching',86.3,.7),('impact-bass-2',86.3,.6),('sparkle',86.4,.4)])

sc('s26',87.68,'whip',bg('s26','showroom','day',0)+car('c26',600,1290,'civic',RED,1.45)+''.join(at(f'n26{i}',210,960,note(130),op=0).replace('class="j"','class="j n26"') for i in range(11))+person('p26',190,1760,1.0,**NAIM,faces=('grin',))+pill('l26',640,560,'CIVIC FL1',110,'#fff')+stamp('st26',690,800,'DEPOSIT','#1f9a4f',150,-7),
'''inn("#c26", A, { x: 900 }, 0.4, "power3.out"); pop("#l26", @89.7); stream("n26", @87.9, @90.4, 440, 200, 420, 0.5); pose("p26", { al: 20, ar: 80, fr: 30 }); wag("p26", "ar", @87.9, @90.4, 70, 110, 0.14); slam("#st26", @91.0); shk(S, @91.0, 34); lamp("c26", @91.05); mv("p26", @91.0, { al: 140, ar: 140 }); osc("#c26-b", @91.1, B, { y: -10 }, 0.1);''',
[('coin',88.0,.35),('coin',88.5,.35),('coin',89.0,.35),('coin',89.5,.35),('coin',90.0,.35),('stamp',91.0,1.0),('vroom',91.1,.35)])

sc('s27',92.16,'punch',rays('ry27','#7a2bd0','#a044f0',540,860,14)+rain('mn27',note(120),12,9)+confetti('cf27',24)+title('t27',540,330,'UNTUNG!',290,'#ffd22e',46,-5)+person('p27',540,1720,1.2,**NAIM,faces=('shock','grin'),held_l=CASH(),held_r=CASH(),glasses=0),
'''to("#ry27", A, { rotation: 90 }, B - A, "none"); face("p27", "grin", @92.94); slam("#t27", @92.94); shk(S, @92.94, 36); fall("mn27", @92.6, B, 1.4); fall("cf27", @92.94, B, 1.7, 500); pose("p27", { al: 60, fl: -130, ar: 60, fr: -130 }); mv("p27", @92.9, { al: 130, fl: 20, ar: 130, fr: 20 }); wag("p27", "al", @93.2, B, 100, 150, 0.22); wag("p27", "ar", @93.2, B, 150, 100, 0.22); wag("p27", "ll", @93.2, B, 0, 16, 0.22); wag("p27", "lr", @93.2, B, 16, 0, 0.22); osc("#p27", @93.2, B, { y: -50 }, 0.22); osc("#t27", @93.2, B, { scale: 1.08 }, 0.22); wag("p27", "head", @93.2, B, -10, 10, 0.22);''',
[('sparkle',92.2,.35),('impact-bass-2',92.94,.6),('kaching',93.3,.4),('chime',94.9,.4),('kaching',95.1,.4)])

contoh('s28',97.0,'',None,'3',97.3)

sc('s29',98.6,'whipr',bg('s29','hw','dawn',clouds='dawn')+at('ch29a',0,0,chain(560,1400,720,1330,4,20))+at('ch29b',0,0,chain(740,1330,900,1440,5,30))+at('bl29',930,1450,ball(110))+car('c29',420,1410,'alza',SIL,1.15)+title('n29',540,270,'AIMAN TINO',180,'#ffd22e',32)+pill('l29',600,500,'ALZA',120)+stamp('st29',610,770,'BEBAS HUTANG','#1f9a4f',122,-6)+person('p29',160,1780,.95,**AIMAN,faces=('smile','grin')),
'''inn("#p29", A, { x: -400 }, 0.35); slam("#n29", @98.75); drive("c29", @99.5, 1200, 0.7, 3); inn("#ch29a", @99.9, { opacity: 0 }, 0.1); inn("#ch29b", @99.9, { opacity: 0 }, 0.1); inn("#bl29", @99.5, { x: 1200 }, 0.7, "power3.out"); slam("#l29", @100.65); pose("p29", { al: 12, ar: 12 }); mv("p29", @100.2, { ar: 75 });
const t = @102.34; flash(t, 0.8); shk(S, t, 40); to("#ch29a", t, { x: -260, y: 700, rotation: -40 }, 0.5, "power2.in"); to("#ch29b", t, { x: 400, y: 600, rotation: 50 }, 0.5, "power2.in"); to("#bl29", t, { x: 900, y: 120, rotation: 540 }, 0.7, "power2.in"); slam("#st29", @102.5); face("p29", "grin", t); mv("p29", t, { al: 145, ar: 145 }); wag("p29", "al", t + 0.3, B, 130, 160, 0.14); osc("#c29", t + 0.1, B, { y: -30 }, 0.14);''',
[('pop',98.8,.4),('vroom',99.5,.3),('pop',100.65,.4),('snap',102.34,.5),('impact-bass-2',102.34,.35),('stamp',102.5,.35),('sparkle',102.75,.3)])

sc('s30',103.32,'up',inspect('30',0,'alza',SIL,0)+at('mg30',540,1040,magnifier(170))+title('t30',540,250,'INSPECT',170,'#ffd22e',30)+tag('tg30',540,640,'RM25,000','KITA AMBIL','#35c759',1.6,470),
'''inn("#c30", A, { y: 700 }, 0.4, "power3.out"); slam("#t30", @104.0); inn("#mg30", @103.8, { x: 900, y: -600 }, 0.3, "power3.out"); to("#mg30", @104.1, { x: -320, y: 40 }, 0.4, "power2.inOut"); to("#mg30", @104.55, { x: 320, y: 20 }, 0.45, "power2.inOut"); to("#mg30", @105.05, { x: 1100 }, 0.25, "power2.in"); drop("#tg30", @105.1, 1300, 0.45); cnt("#tg30-n", @105.3, 0.75, 5000, 25000); bump("#tg30", @106.2); shk(S, @106.2, 30);''',
[('ping',104.2,.35),('ping',104.7,.35),('typing',105.3,.5,.7),('kaching',106.2,.6)])

sc('s31',106.85,'zoom',bg('s31','showroom','dark',0)+at('gl31',540,1080,C(0,0,620,'url(#glowb)',0))+car('c31',540,1290,'alphard',WHT,1.45)+f'<g transform="translate(540 1290) scale(1.62,1.86) translate(0 34)">{at("cv31",0,0,spr("cover",(-420,-440,840,490)))}</g>'+title('t31',540,300,'ALPHARD',240,'#fff',40)+pill('l31',540,530,'AGH40',140,'#ffd22e'),
'''show("#gl31", 0, 0); osc("#cv31", A, @107.9, { scaleY: 1.02 }, 0.2); osc("#cv31", @107.4, @108.05, { rotation: 1.2 }, 0.08); tl.to("#cv31", { y: -1100, x: 260, rotation: 30, duration: 0.42, ease: "power3.in" }, @108.05); flash(@108.42, 0.7); to("#gl31", @108.42, { opacity: 0.8 }, 0.2); shk(S, @108.42, 34); lamp("c31", @108.42); slam("#t31", @108.42); slam("#l31", @108.62); cam0(S, 540, 1050, 1.12); cam(S, @108.3, 540, 960, 1, 0.4);''',
[('riser2',107.2,.45),('whoosh',108.1,.5),('impact-bass-2',108.42,.8),('sparkle',108.5,.5)])

sc('s32',109.3,'whip',bg('s32','showroom','day',0)+car('c32a',250,560,'alza',SIL,.72)+pill('l32a',250,270,'ALZA',90)+car('c32b',640,1300,'alphard',WHT,1.2)+pill('l32b',800,700,'AGH40',90)+f'<g transform="translate(540 820)">{SL(-410,-60,820,120,"#ffffff",60)}{at("br32",-390,0,SL(0,-42,780,84,"#2fc457",42,30,0))}{T(0,28,78,"DEPOSIT","#1b1318",0)}</g>'+title('n32',745,470,'RM25,000',135,'#5fe07a',32)+''.join(at(f'n32{i}',330,470,note(130),op=0).replace('class="j"','class="j n32"') for i in range(14))+tick('tk32',540,1050,1.0)+person('p32',130,1780,.9,**AIMAN,faces=('smile','grin')),
'''inn("#c32a", @110.1, { x: -700 }, 0.45, "power3.out"); pop("#l32a", @110.9); slam("#n32", @111.7); shk(S, @111.7, 20); inn("#c32b", A, { x: 900 }, 0.45, "power3.out"); pop("#l32b", @109.9); gsap.set("#br32", { scaleX: 0 }); stream("n32", @112.6, @114.7, 180, 330, 160, 0.5); tl.to("#br32", { scaleX: 1, duration: 1.7, ease: "power1.inOut" }, @112.9); slam("#tk32", @114.95); shk(S, @114.95, 26); lamp("c32b", @114.95); pose("p32", { al: 12, ar: 12 }); mv("p32", @111.7, { ar: 110 }); mv("p32", @114.9, { al: 145, ar: 145 }); face("p32", "grin", @111.7);''',
[('vroom',110.1,.25),('kaching',111.7,.55),('coin',112.7,.35),('coin',113.1,.35),('coin',113.5,.35),('coin',113.9,.35),('riser2',113.4,.3),('chime',114.95,.5)])

sc('s33',115.36,'punch',rays('ry33','#ffb400','#ffd22e',540,820,floor=1190)+title('t33',540,350,'YA, BOLEH!',240,'#fff',42,-4)+person('p33',400,1800,1.16,**ROZY,faces=('grin',))+tick('tk33',820,900,1.25),
'''to("#ry33", A, { rotation: 40 }, B - A, "none"); slam("#t33", @115.9); slam("#tk33", @116.0); shk(S, @116.0, 40); pose("p33", { al: 15, ar: 20 }); mv("p33", @115.85, { al: 140, fl: 20, ar: 140, fr: 20 }); wag("p33", "head", A, B, -6, 6, 0.2);''',
[('impact-bass-1',115.95,.6),('chime',116.0,.5)])

RW=lambda i,y,a,b,c: at(f'r34{i}',30,y,C(-380,0,50,c,8)+T(-380,30,80,str(i+1),'#fff',0)+T(-300,-6,64,a,K,0,a='start')+T(-300,64,74,b,c,0,a='start'))
sc('s34',117.34,'whip',bg('s34','office')+f'<g transform="translate(540 640)">{spr("board",(-520,-510,1040,1040))}</g>'+title('t34',540,320,'KONSEP TRADE-IN',118,'#d3202a',0)+f'<g transform="translate(540 0)">{RW(0,500,"HUTANG LEBIH TINGGI","TAMBAH DUIT","#d3202a")}{RW(1,730,"KERETA LEBIH TINGGI","DAPAT CASH","#1f9a4f")}{RW(2,960,"BEBAS HUTANG","SEMUA JADI DEPOSIT","#2f6fd6")}</g>'+person('p34',905,1930,.84,**ROZY,faces=('talk',)),
'''talk("p34", A, B); pose("p34", { al: 60, fl: 60, ar: 15 }); inn("#r340", @118.3, { x: -900 }, 0.32); inn("#r341", @119.1, { x: -900 }, 0.32); inn("#r342", @119.9, { x: -900 }, 0.32); mv("p34", @118.3, { al: 125, fl: 20 }); mv("p34", @119.1, { al: 110 }); mv("p34", @119.9, { al: 95 }); wag("p34", "head", A, B, -5, 5, 0.4); osc("#t34", @120.0, B, { scale: 1.07 }, 0.2);''',
[('key-press',118.35,.7),('key-press',119.15,.7),('key-press',119.95,.7)])

Q=lambda id,x,y,s=1: at(id,x,y,bubble(170,170,'?',140,0),s)
sc('s35',121.32,'zoom',bg('s35','city','sunset',clouds='sunset')+person('p35a',130,1560,.8,skin='#d79a6c',shirt='#ef6a7a',hair='tudung',hc='#ef6a7a',faces=('think',))+person('p35b',950,1560,.8,skin='#bd7f55',shirt='#4a90d9',hair='side',faces=('think',))+person('p35c',350,1700,.95,skin='#c98a5e',shirt='#7a4fc0',hair='short',faces=('think',))+person('p35d',740,1700,.95,skin='#e0aa7e',shirt='#f0a93a',hair='bun',faces=('think',))+Q('q1',140,640)+Q('q2',940,620)+Q('q3',360,560,1.2)+Q('q4',730,540,1.2)+title('t35',540,270,'RAMAI TAK FAHAM',138,'#ffd22e',28),
'''["a", "b", "c", "d"].forEach((k, i) => { pose("p35" + k, { al: 10, ar: 30, fr: -150 }); wag("p35" + k, "head", A + i * 0.05, B, -9, 9, 0.3); pop("#q" + (i + 1), @121.5 + i * 0.13); osc("#q" + (i + 1), @122.2 + i * 0.05, B, { rotation: 12, y: -18 }, 0.22); }); slam("#t35", @122.1); shk(S, @122.1, 18); mv("p35a", @122.9, { al: 45, ar: 45, fr: 30, fl: 30 }); mv("p35d", @122.9, { al: 45, ar: 45, fr: 30, fl: 30 });''',
[('pop',121.5,.35),('pop',121.63,.35),('pop',121.76,.35),('pop',121.89,.35),('glitch-1',122.1,.15)])

MEGA=spr('mega',(-140,-190,400,360))
WAVES=''.join(P(f'M{i*56} {-60-i*44} Q{56+i*70} 0 {i*56} {60+i*44}','none',20,'#fff') for i in range(3))
sc('s36',123.7,'punch',rays('ry36','#d3202a','#f0453a',540,760,18)+person('p36',430,2280,1.5,**{**ROZY,'txt':''},faces=('talk','grin'))+at('hd36',640,1180,MEGA,1.25,-10)+at('wv36',900,1130,WAVES,1,-10)+title('t36',540,280,'NAK TRADE-IN?',180,'#ffd22e',34,-3),
'''to("#ry36", A, { rotation: 50 }, B - A, "none"); talk("p36", A, B); pose("p36", { al: 20, ar: 34, fr: -168 }); mv("p36", @124.3, { al: 140, fl: 15 }); wag("p36", "al", @124.7, B, 125, 150, 0.16); inn("#hd36", A, { scale: 0.1 }, 0.3); osc("#hd36", @124.28, B, { rotation: 5, scale: 1.05 }, 0.12); shk(S, @124.35, 30); tl.fromTo("#wv36", { scale: 0.5, opacity: 1 }, { scale: 1.5, opacity: 0, duration: 0.38, repeat: Math.floor((B - A) / 0.38), ease: "power1.out" }, A + 0.2); slam("#t36", @125.42); shk(S, @125.42, 20); wag("p36", "head", A, B, -5, 5, 0.3);''',
[('impact-bass-1',124.35,.6),('impact-bass-1',125.42,.45)])

GER=spr('geran',(-180,-160,360,320))
ODO=spr('odo',(-180,-105,360,250))+'<g transform="translate(0 70)"><g id="nd37" class="j">'+spr('needle',(-30,-140,60,170),120,'#ff3b30')+'</g></g>'
CARD=lambda id,y,inner,lb: at(id,540,y,SL(-330,-155,660,310,'#ffffff',36)+f'<g transform="translate(-150 0)">{inner}</g>'+T(34,24,72,lb,K,0,a='start'))
sc('s37',126.56,'up',rays('ry37','#0f8f7f','#14a894',540,860)+at('ph37',540,820,spr('phone',(-440,-730,880,1480)))+CARD('k37a',480,car('c37',0,74,'myvi',YEL,.52)+P('M-150 -60 V-110 H-100 M150 -60 V-110 H100 M-150 60 V110 H-100 M150 60 V110 H100','none',9),'GAMBAR')+CARD('k37b',810,GER,'GERAN')+CARD('k37c',1140,ODO,'MILEAGE'),
'''to("#ry37", A, { rotation: 50 }, B - A, "none"); inn("#ph37", A, { y: 1700, rotation: 10 }, 0.4, "power3.out"); inn("#k37a", @127.4, { x: 900 }, 0.3); flash(@127.9, 0.9, 0.2); shk(S, @127.9, 14); inn("#k37b", @128.9, { x: -900 }, 0.25); inn("#k37c", @129.3, { x: 900 }, 0.25); gsap.set("#nd37", { rotation: -80 }); to("#nd37", @129.4, { rotation: 55 }, 0.5, "back.out(2)");''',
[('whoosh-short',127.4,.3),('shutter',127.9,.9),('pop',128.98,.5),('pop',129.4,.5)])

sc('s38',130.08,'zoom',rays('ry38','#2b3a8f','#4560d8',540,800,floor=1210)+title('t38',540,300,'ANGGARAN',200,'#ffd22e',36)+title('t38b',540,470,'KERETA KORANG',130,'#fff',28)+at('mc38',540,800,spr('calc',(-500,-230,1000,470))+''.join(f'<g transform="translate({-170+i*122+(36 if i>1 else 0)} 0)">{T(0,52,164,"0","#2b1117",0,id=f"sl38{i}")}</g>' for i in range(5))+T(31,96,120,',','#ffffff',12))+car('c38',540,1330,'myvi',YEL,1.05),
'''to("#ry38", A, { rotation: 50 }, B - A, "none"); slam("#t38", @130.5); slam("#t38b", @130.9); pop("#mc38", A + 0.05); for (let k = 0; k < 5; k++) { let n = 0; for (let t = A + 0.2; t < @132.3 + k * 0.04; t += 0.07) tl.set("#sl38" + k, { textContent: String((k * 3 + n++ * 7) % 10) }, t); tl.set("#sl38" + k, { textContent: "?" }, @132.3 + k * 0.04); } shk(S, @132.4, 24); osc("#mc38", @132.5, B, { scale: 1.05 }, 0.12); osc("#c38", A, B, { y: -12 }, 0.2);''',
[('typing',130.3,.45,1.0),('typing',131.3,.45,.95),('ping',132.4,.6),('impact-bass-1',132.4,.45)])

BULB=lambda id,x,y: at(id,x,y,C(0,0,170,'url(#glow)',0)+spr('bulb',(-90,-110,180,230)))
sc('s39',134.27,'iris',bg('s39','classroom')+person('p39a',230,1800,1.0,**JUN,faces=('think','grin'))+person('p39b',540,1850,1.05,**NAIM,faces=('think','grin'))+person('p39c',850,1800,1.0,**AIMAN,faces=('think','grin'))+BULB('bu39a',230,720)+BULB('bu39b',540,720)+BULB('bu39c',850,720),
'''[["a", @134.9], ["b", @135.42], ["c", @136.0]].forEach(([k, t]) => { pose("p39" + k, { al: 10, ar: 30, fr: -150 }); wag("p39" + k, "head", A, t, -8, 8, 0.3); pop("#bu39" + k, t); face("p39" + k, "grin", t); mv("p39" + k, t, { al: k == "a" ? 140 : 20, fl: k == "a" ? 20 : 0, ar: k == "c" ? 140 : 20, fr: k == "c" ? 20 : 0 }); if (k == "b") mv("p39b", t + 0.01, { al: 24, fl: 0 }); shk(S, t, 10); osc("#bu39" + k, t + 0.4, B, { scale: 1.12 }, 0.25); });''',
[('ping',134.9,.5),('ping',135.42,.5),('chime',136.0,.5)])

HAT=spr('hat',(-250,-270,500,310))
sc('s40',137.36,'whip',rays('ry40','#3b1f5e','#4d2a7a',540,800)+at('ht40',540,1270,HAT,1.3)+at('m40',540,820,car('c40',0,0,'myvi',YEL,1.1))+at('wd40',860,520,spr('wand',(-190,-40,240,320))+burst('#ffd22e','#fff',8,60))+cross('x40',540,760,1.9)+title('t40',540,300,'BUKAN SUKA-SUKA!',148,'#fff',30),
'''to("#ry40", A, { rotation: -40 }, B - A, "none"); inn("#m40", A + 0.1, { y: 420, scale: 0.2 }, 0.4); osc("#wd40", A, @138.6, { rotation: -26 }, 0.16); slam("#t40", @137.7); slam("#x40", @138.75); shk(S, @138.75, 44); flash(@138.75, 0.6, 0.2); to("#m40", @138.9, { y: 460, scale: 0.1 }, 0.3, "power2.in"); to("#wd40", @138.8, { y: 1400, rotation: 200 }, 0.5, "power2.in");''',
[('sparkle',137.45,.35),('impact-bass-1',137.7,.4),('error',138.75,.9),('impact-bass-2',138.75,.6)])

CAL=lambda i: at(f'cl41{i}',0,0,spr('cal',(-330,-310,680,700),i,res=1.1))
sc('s41',139.95,'zoom',bg('s41','hw','day',clouds='day')+f'<g transform="translate(540 760)">{"".join(CAL(i) for i in(5,4,3,2,1))}</g>'+title('t41',540,300,'SETIAP 4-5 TAHUN',150,'#ffd22e',30)+car('c41a',300,1340,'myvi',YEL,.75)+car('c41b',800,1340,'civic',RED,.75),
'''[1, 2, 3, 4].forEach((n, i) => tl.to("#cl41" + n, { y: -1300, x: i % 2 ? 300 : -300, rotation: i % 2 ? 40 : -40, duration: 0.42, ease: "power2.in" }, [@140.3, @140.7, @141.15, @142.35][i])); slam("#t41", @141.95); shk(S, @141.95, 24); tl.fromTo("#c41a", { x: 0 }, { x: -700, duration: 0.6, ease: "power2.in", immediateRender: false }, @141.0); drive("c41b", @141.3, 900, 0.6, 3); osc("#cl415", @142.6, B, { rotation: 3 }, 0.1);''',
[('whoosh-short',140.35,.35),('whoosh-short',140.75,.35),('whoosh-short',141.2,.35),('vroom',141.3,.3),('impact-bass-1',141.95,.5),('whoosh-short',142.4,.35)])

sc('s42',143.35,'whip',bg('s42','grid')+P('M160 520 Q420 560 560 900 Q700 1190 960 1210','none',22,'#ff4a3d','id="g42a" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"')+P('M160 520 Q560 590 960 760','none',22,'#35d06a','id="g42b" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"')+at('c42a',160,510,car('c42aa',0,0,'bezza','#8b94a5',.4,1))+at('c42b',160,510,car('c42bb',0,0,'alphard',WHT,.4,1))+title('t42',540,290,'SUSUT NILAI',190,'#ffd22e',34)+pill('l42a',400,1130,'JATUH LAJU',70,'#ff4a3d','#fff')+pill('l42b',690,480,'JATUH PERLAHAN',70,'#35d06a',K),
'''slam("#t42", @144.0); shk(S, @144.0, 18); const pa = [[0,0,2],[135,40,18],[260,140,40],[400,390,62],[520,560,48],[660,660,22],[800,690,4]], pb = [[0,0,6],[200,38,11],[400,95,14],[600,160,17],[800,240,18]];
const ride = (el, pts, t, d) => tl.to(el, { keyframes: { x: pts.map((p) => p[0]), y: pts.map((p) => p[1]), rotation: pts.map((p) => p[2]) }, duration: d, ease: "none" }, t);
tl.fromTo("#g42a", { strokeDashoffset: 100 }, { strokeDashoffset: 0, duration: 1.0, ease: "none" }, @145.0); ride("#c42a", pa, @145.0, 1.0); shk(S, @145.0 + 0.9, 26); pop("#l42a", @145.9); tl.fromTo("#g42b", { strokeDashoffset: 100 }, { strokeDashoffset: 0, duration: 1.5, ease: "none" }, @145.0); ride("#c42b", pb, @145.0, 1.5); pop("#l42b", @146.3);''',
[('impact-bass-1',144.0,.45),('slide',145.0,.5),('impact-bass-1',145.9,.5),('pop',146.35,.45)])

sc('s43',147.2,'whip',bg('s43','downhill',clouds='day')+''.join(at(f'c43{i}',x,y,car(f'c43{i}x',0,0,m,c,.62,1),1,21.8) for i,(x,y,m,c) in enumerate(((80,840,'alphard',BLK),(380,960,'stepwgn',WHT),(690,1084,'civic',RED),(980,1200,'bezza',BLU))))+title('t43',540,300,'SEMUA TURUN',190,'#fff',36)+at('ar43',870,560,arrow('#ff4a3d'),1.5,60),
'''[0, 1, 2, 3].forEach((i) => { tl.fromTo("#c43" + i, { x: -620 }, { x: 260, duration: B - A, ease: "none" }, A); $$(`#c43${i}x-w1,#c43${i}x-w2`).forEach((w) => tl.to(w, { rotation: -900, duration: B - A, ease: "none" }, A)); }); slam("#t43", @148.88); shk(S, @148.88, 26); inn("#ar43", @148.9, { y: -500, opacity: 0 }, 0.3); osc("#ar43", @149.2, B, { y: 30 }, 0.14);''',
[('slide',148.7,.45),('impact-bass-1',148.88,.5)])

sc('s44',149.85,'zoom',bg('s44','showroom','dark')+at('sp44',540,0,P('M-60 -120 H60 L330 1330 H-330Z','url(#beam)',0))+car('c44a',150,1290,'bezza','#56607a',.7)+car('c44b',930,1290,'myvi','#56607a',.7,1)+car('c44c',540,1310,'alphard',WHT,1.12)+tick('tk44',830,720,.9)+title('t44',540,300,'BIJAK PILIH!',210,'#ffd22e',38,-3)+person('p44',215,1830,1.05,**ROZY,faces=('talk','grin'),glasses=1),
'''talk("p44", A, @152.0); show("#sp44", 0, 0); osc("#sp44", @150.2, @151.7, { rotation: 14 }, 0.4); show("#sp44", @150.2); pose("p44", { al: 10, ar: 30, fr: -150 }); wag("p44", "head", A, B, -5, 5, 0.35); lamp("c44c", @152.12); slam("#tk44", @152.12); slam("#t44", @152.12); shk(S, @152.12, 34); face("p44", "grin", @152.3); mv("p44", @152.12, { ar: 110, fr: 10 }); osc("#c44c", @152.2, B, { y: -18 }, 0.13);''',
[('ping',150.3,.4),('impact-bass-2',152.12,.6),('chime',152.15,.5)])

sc('s45',154.15,'iris',bg('s45','japan',clouds='sakura')+confetti('cf45',14,8).replace('#35c7ff','#ffb7cf').replace('#ffd22e','#ffd3e0').replace('#5fe07a','#ff9fc0').replace('#ff4a5a','#ffb7cf')+car('c45',660,1420,'alphard',WHT,1.15)+title('t45',540,240,'KERETA RECON',190,'#fff',36)+title('t45b',540,420,'DARI JEPUN',210,'#d8332f',36),
'''fall("cf45", A, B, 3.2, 200); drive("c45", @154.9, 1100, 0.8, 3); lamp("c45", @155.75); slam("#t45", @155.75); shk(S, @155.98, 20); slam("#t45b", @156.4); shk(S, @156.4, 34);''',
[('vroom',154.9,.4),('impact-bass-1',155.75,.45),('impact-bass-2',156.4,.6)])

def show(n,t,m,col,c1,c2,a,b,ta,tb,tr):
    sc(n,t,tr,rays('ry'+n,c1,c2,540,960,18,floor=1130)+title('a'+n,540,270,a,250 if len(a)<8 else 230,'#fff',42)+(pill('b'+n,540,485,b,140,'#ffd22e') if b else '')+at('gl'+n,540,1080,C(0,0,560,'url(#glow)',0),op=0)+front('f'+n,540,1310,m,col,1.26),
f'''to("#ry{n}", A, {{ rotation: 40 }}, B - A, "none"); tl.fromTo("#f{n}", {{ scale: 0.12, y: -240 }}, {{ scale: 1, y: 0, duration: 0.3, ease: "back.out(1.4)" }}, A + 0.05); tl.to(".f{n}-l", {{ keyframes: {{ opacity: [0, 1, 0.1, 1] }}, duration: 0.3 }}, A + 0.3); to("#gl{n}", A + 0.3, {{ opacity: 0.7 }}, 0.2); slam("#a{n}", @{ta}); shk(S, @{ta}, 36); '''+(f'slam("#b{n}", @{tb}); ' if b else '')+f'''osc("#f{n}", A + 0.45, B, {{ y: -14 }}, 0.12);''',
[('vroom',t,.45),('impact-bass-1',ta,.65)]+([('pop',tb,.5)] if b else []))
show('s46',156.95,'alphard',WHT,'#22304f','#2f426c','ALPHARD','AGH40',157.12,157.6,'punch')
show('s47',158.5,'vellfire',BLK,'#7d0f20','#a51a2e','VELLFIRE','TAHA40',158.7,159.05,'whip')
show('s48',160.1,'civic',RED,'#0f5f8f','#1680bd','CIVIC','FL1',160.3,160.6,'whipr')
show('s49',161.25,'stepwgn',WHT,'#1f7a4a','#2a9d61','STEPWGN','',161.42,0,'whip')

SHIP=spr('ship',(-580,-460,1160,680))
sc('s50',161.95,'whip',bg('s50','port',clouds='day')+at('sh50',560,1020,SHIP,.95)+at('cr50',0,0,spr('crane',(-60,130,1000,1200),res=1.1))+at('hk50',600,300,spr('hook',(-200,-10,400,540))+car('c50h',0,700,'alphard',WHT,.75))+car('c50a',220,1480,'civic',RED,.8)+car('c50b',800,1480,'stepwgn',WHT,.85)+title('t50',560,200,'BANYAK LAGI!',180,'#ffd22e',34),
'''inn("#sh50", A, { x: 500 }, 1.2, "power2.out"); osc("#sh50", A + 1.2, B, { y: 10 }, 0.4); osc("#hk50", A, B, { rotation: 4 }, 0.5); inn("#hk50", A, { y: -300 }, 0.9, "power2.out"); slam("#t50", @162.4); shk(S, @162.4, 22); drive("c50a", @162.4, -900, 0.6, 3); drive("c50b", @162.7, 900, 0.6, 3); cam0(S, 540, 960, 1);''',
[('ship',162.0,.3),('impact-bass-1',162.4,.45),('vroom',162.7,.3)])

sc('s51',163.95,'zoom',rays('ry51','#123a7a','#1a4c9e',540,760)+at('gl51',540,740,C(0,0,700,'url(#glow)',0))+at('sd51',540,760,spr('shield',(-430,-470,860,910),res=1.6),1.12)+confetti('cf51',20,4),
'''to("#ry51", A, { rotation: 40 }, B - A, "none"); inn("#sd51", A, { scale: 0.1, rotation: -200 }, 0.45); bump("#sd51", @164.66); shk(S, @164.66, 40); flash(@164.66, 0.6); fall("cf51", @164.7, B, 1.5, 500); $$(".cf51").forEach((e) => tl.set(e, { y: -300 }, 0));''',
[('impact-bass-2',164.66,.75),('sparkle',164.7,.5)])

sc('s52',165.3,'up',bg('s52','showroom','day',0)+car('c52a',215,1280,'alphard',BLK,.92,1)+car('c52b',880,1280,'civic',RED,.92)+title('t52',540,280,'ROZY',330,'#ffd22e',50)+pill('u52a',540,510,'KERETA RECON JEPUN',88,'#d12a34','#fff')+pill('u52b',540,650,'WARANTI 10 TAHUN',84,'#fff')+person('p52',540,1800,.98,**ROZY,faces=('talk','grin'))+confetti('cf52',22,12),
'''talk("p52", A, @167.12); face("p52", "grin", @167.14); drive("c52a", A, -900, 0.6, 3); drive("c52b", A, 900, 0.6, 3); lamp("c52b", A + 0.7); slam("#t52", @165.72); shk(S, @165.72, 36); pop("#u52a", @165.95); pop("#u52b", @166.2); pose("p52", { al: 15, ar: 15 }); mv("p52", A + 0.2, { ar: 140, fr: 10 }); wag("p52", "fr", A + 0.4, B, -10, 40, 0.18); pop("#bt52", @166.35, 0.4); osc("#bt52", @166.9, B, { scale: 1.06 }, 0.28); fall("cf52", @165.72, B, 1.9, 500); $$(".cf52").forEach((e) => tl.set(e, { y: -300 }, 0)); wag("p52", "head", A, B, -5, 5, 0.3);''',
[('impact-bass-2',165.72,.7),('pop',165.95,.4),('pop',166.2,.4),('notification',166.4,.5),('sparkle',166.95,.4)],top=at('bt52',540,1640,spr('pill',(-430,-100,860,220),'BERMINAT? ROGER!',104,'#25d366','#ffffff')))
