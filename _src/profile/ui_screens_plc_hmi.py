from PIL import Image, ImageDraw, ImageFont
FP='C:/Windows/Fonts/'
def F(sz,b=False): return ImageFont.truetype(FP+('malgunbd.ttf' if b else 'malgun.ttf'),sz)
def M(sz,b=False): return ImageFont.truetype(FP+('consolab.ttf' if b else 'consola.ttf'),sz)
W,H=1600,900
BLUE=(24,87,165); DK=(40,48,60); GR=(110,120,135); LN=(205,212,222); BG=(243,245,248)

def title(d,txt,sub=''):
    d.rectangle((0,0,W,34),fill=(32,40,54)); d.text((14,6),txt,font=F(18,True),fill=(235,240,248))
    for i,x in enumerate((W-110,W-70,W-30)): d.text((x,5),['—','□','✕'][i],font=F(18),fill=(200,208,220))
    d.rectangle((0,34,W,64),fill=(228,232,238))
    x=14
    for m in ['파일','편집','보기','프로젝트','빌드','온라인','도구','창','도움말']:
        d.text((x,40),m,font=F(16),fill=DK); x+=int(d.textlength(m,font=F(16)))+26
    d.rectangle((0,64,W,102),fill=(240,243,247)); d.line((0,102,W,102),fill=LN)
    x=14
    for i in range(18):
        d.rounded_rectangle((x,70,x+26,96),3,fill=(255,255,255),outline=LN); 
        c=[BLUE,(60,150,90),(200,90,50),GR][i%4]; d.rectangle((x+7,77,x+19,89),fill=c) if i%3 else d.ellipse((x+7,77,x+19,89),fill=c)
        x+=34+(14 if i in (3,8,12) else 0)

def ladder():
    im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    title(d,'PUMP_STATION_01 - PLC 프로그램 편집기 [오프라인]')
    # left tree
    d.rectangle((0,102,300,H-170),fill=BG); d.line((300,102,300,H-170),fill=LN)
    d.text((14,110),'프로젝트 탐색기',font=F(15,True),fill=GR)
    tree=[(0,'– PUMP_STATION_01',1),(1,'– 구성',0),(2,'  PLC  M262',0),(2,'  Ethernet  (MQTT/Modbus TCP)',0),(2,'  I/O 모듈  8DI / 8DO / 4AI',0),(1,'– 응용 프로그램',0),(2,'– 프로그램',0),(3,'  ▶ 펌프제어 (래더)',2),(3,'  ▷ 알람처리 (래더)',0),(3,'  ▷ 인버터통신 (ST)',0),(3,'  ▷ 데이터전송 (ST)',0),(2,'– 전역 변수',0),(3,'  IO_매핑',0),(3,'  운전_상태',0),(1,'– HMI 연결',0),(2,'  운전화면 태그',0)]
    y=138
    for lv,t,s in tree:
        if s==2: d.rectangle((6,y-3,294,y+22),fill=(214,228,247))
        d.text((16+lv*18,y),t,font=F(15,s==1),fill=BLUE if s==2 else DK); y+=27
    # tabs
    d.rectangle((300,102,W,138),fill=(236,240,245))
    d.rectangle((306,106,520,138),fill=(255,255,255),outline=LN); d.text((320,112),'펌프제어 [래더]',font=F(15,True),fill=DK)
    d.text((540,112),'알람처리',font=F(15),fill=GR); d.text((630,112),'IO_매핑',font=F(15),fill=GR)
    # grid area
    x0,x1=340,1560; L=370; R=1530
    y=160
    rungs=[
     ('Rung 1  펌프 기동/정지 (자기유지)',[('NO','START_PB','%I0.0'),('NC','STOP_PB','%I0.1'),('NC','OVL_TRIP','%I0.2')],('OUT','PUMP_RUN','%Q0.0'),[('NO','PUMP_RUN','%Q0.0')]),
     ('Rung 2  HMI 기동 허가 (현장 PLC 우선)',[('NO','REMOTE_EN','%M10.0'),('NO','HMI_START','%M20.0'),('NC','FAULT','%M30.0')],('OUT','START_CMD','%M10.1'),[]),
     ('Rung 3  운전 시간 누적',[('NO','PUMP_RUN','%Q0.0')],('BLK','TON  PT: T#1s','RUN_TMR'),[]),
     ('Rung 4  과부하 알람',[('NO','OVL_TRIP','%I0.2')],('OUT','ALM_OVL','%M30.1'),[]),
     ('Rung 5  데이터 전송 요청 (MQTT)',[('NO','PUMP_RUN','%Q0.0'),('NO','COMM_OK','%M40.0')],('OUT','SEND_DATA','%M40.1'),[]),
    ]
    for ci,(cm,cons,coil,par) in enumerate(rungs[:4]):
        d.text((x0,y),'// '+cm,font=F(14),fill=(30,140,80))
        ry=y+70
        d.text((x0-34,ry-12),str(ci+1),font=M(18,True),fill=GR)
        d.line((L,ry-30,L,ry+62 if par else ry+34),fill=DK,width=3); d.line((R,ry-30,R,ry+62 if par else ry+34),fill=DK,width=3)
        d.line((L,ry,R,ry),fill=DK,width=2)
        n=len(cons); sp=(R-L-330)/(n)
        xs=[L+60+i*sp for i in range(n)]
        for (k,nm,ad),cx in zip(cons,xs):
            cx=int(cx); d.line((cx,ry-18,cx,ry+18),fill=DK,width=3); d.line((cx+34,ry-18,cx+34,ry+18),fill=DK,width=3)
            if k=='NC': d.line((cx+4,ry+14,cx+30,ry-14),fill=DK,width=2)
            d.text((cx-8,ry-52),nm,font=M(15,True),fill=BLUE); d.text((cx-4,ry+22),ad,font=M(14),fill=GR)
        # coil
        k,nm,ad=coil
        cx=R-120
        if k=='OUT':
            d.arc((cx,ry-20,cx+44,ry+20),90,270,fill=DK,width=3); d.arc((cx+10,ry-20,cx+54,ry+20),270,450,fill=DK,width=3)
            d.text((cx-30,ry-52),nm,font=M(15,True),fill=BLUE); d.text((cx-10,ry+24),ad,font=M(14),fill=GR)
        else:
            d.rectangle((cx-60,ry-30,cx+50,ry+30),outline=DK,width=3); d.text((cx-52,ry-24),'TON',font=M(16,True),fill=DK); d.text((cx-52,ry+2),'PT T#1s',font=M(13),fill=GR)
            d.text((cx-60,ry-52),ad,font=M(15,True),fill=BLUE)
        if par:
            py=ry+44
            d.line((L+55,ry,L+55,py),fill=DK,width=2); d.line((L+55,py,L+195,py),fill=DK,width=2); d.line((L+195,py,L+195,ry),fill=DK,width=2)
            k,nm,ad=par[0]; cx=L+100
            d.line((cx,py-16,cx,py+16),fill=DK,width=3); d.line((cx+34,py-16,cx+34,py+16),fill=DK,width=3)
            d.text((cx+46,py-10),nm,font=M(13,True),fill=BLUE)
        y=ry+74
        if y>H-200: break
    # bottom panel
    d.rectangle((300,H-170,W,H),fill=(250,251,253)); d.line((300,H-170,W,H-170),fill=LN)
    d.rectangle((300,H-170,W,H-140),fill=(236,240,245)); d.text((314,H-166),'출력   빌드   변수 감시',font=F(15,True),fill=DK)
    for i,t in enumerate(['[16:42:08] 빌드 시작 : PUMP_STATION_01','[16:42:10] 컴파일 완료 — 오류 0 · 경고 0','[16:42:10] 메모리 사용 : 프로그램 18% · 데이터 9%','[16:42:11] 다운로드 준비 완료 (온라인 접속 대기)']):
        d.text((314,H-130+i*24),t,font=F(15),fill=(40,120,70) if i in (1,3) else DK)
    d.rectangle((0,H-30,W,H),fill=BLUE); d.text((14,H-26),'오프라인   |   PLC M262   |   논리 편집   |   Rung 1 / 5',font=F(14),fill=(255,255,255))
    d.rectangle((0,H-170,300,H),fill=BG)
    d.text((14,H-164),'라이브러리',font=F(15,True),fill=GR)
    for i,t in enumerate(['  접점 / 코일','  타이머 / 카운터','  비교 / 연산','  통신 (Modbus · MQTT)','  인버터 제어']): d.text((14,H-136+i*24),t,font=F(14),fill=DK)
    return im

def hmi_edit():
    im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    title(d,'PUMP_STATION_01 - HMI 화면 편집기')
    d.rectangle((0,102,250,H-30),fill=BG); d.line((250,102,250,H-30),fill=LN)
    d.text((14,110),'화면 목록',font=F(15,True),fill=GR)
    for i,(t,s) in enumerate([('▶ 01 운전 화면',2),('  02 알람 목록',0),('  03 트렌드',0),('  04 설정',0)]):
        if s: d.rectangle((6,138+i*27-3,244,138+i*27+22),fill=(214,228,247))
        d.text((16,138+i*27),t,font=F(15),fill=BLUE if s else DK)
    d.text((14,262),'개체',font=F(15,True),fill=GR)
    for i,t in enumerate(['  버튼','  램프','  숫자 표시','  막대 그래프','  트렌드 그래프','  펌프 · 배관 그림','  문자 입력','  화면 이동']):
        d.rounded_rectangle((12,290+i*36,238,290+i*36+30),3,fill=(255,255,255),outline=LN); d.text((22,294+i*36),t,font=F(14),fill=DK)
    # canvas
    d.rectangle((250,102,1250,H-30),fill=(226,230,236))
    cx0,cy0=300,150; cw,ch=900,540
    d.rectangle((cx0+6,cy0+6,cx0+cw+6,cy0+ch+6),fill=(200,205,214))
    d.rectangle((cx0,cy0,cx0+cw,cy0+ch),fill=(18,34,58))
    # screen content
    d.rectangle((cx0,cy0,cx0+cw,cy0+46),fill=(24,87,165)); d.text((cx0+16,cy0+8),'펌프장 운전 화면',font=F(22,True),fill='white'); d.text((cx0+cw-170,cy0+12),'2026-12-07  16:42',font=F(15),fill=(220,232,248))
    # tank & pump
    d.rectangle((cx0+60,cy0+110,cx0+200,cy0+300),outline=(120,170,230),width=3); d.rectangle((cx0+63,cy0+190,cx0+197,cy0+297),fill=(40,110,200))
    d.text((cx0+84,cy0+312),'저수조  62 %',font=F(16,True),fill=(210,225,245))
    d.line((cx0+200,cy0+260,cx0+330,cy0+260),fill=(120,170,230),width=8)
    d.ellipse((cx0+330,cy0+215,cx0+420,cy0+305),fill=(40,110,200),outline=(150,190,240),width=3); d.polygon([(cx0+362,cy0+235),(cx0+362,cy0+285),(cx0+398,cy0+260)],fill='white')
    d.rectangle((cx0+420,cy0+240,cx0+470,cy0+280),fill=(60,70,90))
    d.line((cx0+470,cy0+260,cx0+620,cy0+260),fill=(120,170,230),width=8)
    d.text((cx0+340,cy0+312),'펌프 1',font=F(16,True),fill=(210,225,245))
    d.ellipse((cx0+395,cy0+205,cx0+415,cy0+225),fill=(70,200,110))
    # buttons
    d.rounded_rectangle((cx0+60,cy0+400,cx0+200,cy0+460),8,fill=(60,170,100)); d.text((cx0+98,cy0+414),'기동',font=F(24,True),fill='white')
    d.rounded_rectangle((cx0+230,cy0+400,cx0+370,cy0+460),8,fill=(200,70,60)); d.text((cx0+268,cy0+414),'정지',font=F(24,True),fill='white')
    # values
    for i,(k,v,u) in enumerate([('전류','18.4','A'),('주파수','49.8','Hz'),('압력','3.2','bar')]):
        yy=cy0+80+i*74; d.rounded_rectangle((cx0+640,yy,cx0+870,yy+62),6,fill=(28,48,80),outline=(70,110,170)); d.text((cx0+654,yy+8),k,font=F(14),fill=(160,185,220)); d.text((cx0+660,yy+26),v,font=F(28,True),fill='white'); d.text((cx0+790,yy+34),u,font=F(16),fill=(160,185,220))
    # trend
    d.rounded_rectangle((cx0+420,cy0+380,cx0+870,cy0+520),6,fill=(28,48,80),outline=(70,110,170))
    import math
    pts=[(cx0+436+i*8,cy0+450-int(26*math.sin(i/6.0))-int(10*math.sin(i/2.2))) for i in range(53)]
    d.line(pts,fill=(90,220,150),width=3)
    # selection handles
    sx0,sy0,sx1,sy1=cx0+60,cy0+400,cx0+200,cy0+460
    d.rectangle((sx0-3,sy0-3,sx1+3,sy1+3),outline=(255,170,40),width=2)
    for hx,hy in [(sx0,sy0),(sx1,sy0),(sx0,sy1),(sx1,sy1),((sx0+sx1)//2,sy0),((sx0+sx1)//2,sy1)]: d.rectangle((hx-5,hy-5,hx+5,hy+5),fill=(255,170,40))
    # right properties
    d.rectangle((1250,102,W,H-30),fill=BG); d.line((1250,102,1250,H-30),fill=LN)
    d.text((1266,110),'속성 — 버튼 (기동)',font=F(15,True),fill=GR)
    rows=[('이름','BTN_START'),('연결 태그','HMI_START  %M20.0'),('동작','누르는 동안 ON'),('X / Y','60 / 400'),('크기','140 × 60'),('글자','기동'),('색상','초록 (#3CAA64)'),('잠금 조건','REMOTE_EN = 1'),('권한','운전원')]
    for i,(k,v) in enumerate(rows):
        yy=146+i*44; d.text((1266,yy),k,font=F(14),fill=GR); d.rounded_rectangle((1266,yy+20,W-16,yy+40),3,fill='white',outline=LN); d.text((1274,yy+21),v,font=F(14),fill=DK)
    # bottom of canvas tabs
    d.rectangle((250,H-70,1250,H-30),fill=(236,240,245)); d.text((266,H-62),'디자인   |   미리보기   |   태그 목록   |   통신 설정 (PLC M262 · Modbus TCP)',font=F(15),fill=DK)
    d.rectangle((0,H-30,W,H),fill=BLUE); d.text((14,H-26),'HMI 화면 편집   |   해상도 800 × 480   |   개체 24개   |   저장됨',font=F(14),fill='white')
    return im
if __name__=='__main__':
    ladder().save('ui_ladder.png'); hmi_edit().save('ui_hmi.png')
