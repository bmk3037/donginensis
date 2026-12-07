import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FP='C:/Windows/Fonts/'
def F(sz,b=False): return ImageFont.truetype(FP+('malgunbd.ttf' if b else 'malgun.ttf'),sz)
def coeffs(dst, src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); A.append([0,0,0,x,y,1,-v*x,-v*y]); B+= [u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def ui():
    W,H=1000,690
    im=Image.new('RGB',(W,H),(246,248,251)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,70),fill=(24,87,165)); d.text((28,14),'설비 상태 모니터링',font=F(34,True),fill='white')
    d.text((W-250,22),'12-07  16:42',font=F(26),fill=(215,228,246))
    d.text((28,88),'송풍기 모터 M-201',font=F(30,True),fill=(30,40,56))
    d.rounded_rectangle((W-210,86,W-28,132),22,fill=(222,243,230)); d.ellipse((W-196,100,W-176,120),fill=(48,170,96)); d.text((W-168,92),'운전 중',font=F(26,True),fill=(30,120,70))
    tiles=[('전류','18.4','A',(24,87,165)),('진동','2.1','mm/s',(24,87,165)),('베어링 온도','62','°C',(24,87,165)),('회전속도','1,780','rpm',(24,87,165))]
    tw=(W-28*2-18*3)/4
    for i,(k,v,u,c) in enumerate(tiles):
        x=28+i*(tw+18); d.rounded_rectangle((x,150,x+tw,282),12,fill='white',outline=(208,216,228),width=2)
        d.text((x+16,160),k,font=F(22),fill=(98,110,128)); d.text((x+16,194),v,font=F(52,True),fill=c); d.text((x+16+d.textlength(v,font=F(52,True))+8,226),u,font=F(22),fill=(98,110,128))
    d.rounded_rectangle((28,300,W-28,590),12,fill='white',outline=(208,216,228),width=2)
    d.text((46,308),'최근 1시간 추이',font=F(24,True),fill=(30,40,56))
    for i,(t,c) in enumerate([('전류',(24,87,165)),('진동',(60,170,100)),('온도',(232,120,50))]):
        d.rectangle((560+i*130,320,580+i*130,334),fill=c); d.text((588+i*130,308),t,font=F(22),fill=(98,110,128))
    gx0,gy0,gx1,gy1=60,350,W-50,570
    for k in range(5): d.line((gx0,gy0+k*55,gx1,gy0+k*55),fill=(228,233,241),width=2)
    for si,(c,base,amp,ph) in enumerate([((24,87,165),0.55,0.10,0.0),((60,170,100),0.38,0.07,1.3),((232,120,50),0.72,0.05,2.4)]):
        pts=[]
        for i in range(0,61):
            x=gx0+(gx1-gx0)*i/60; y=gy0+(gy1-gy0)*(1-(base+amp*math.sin(i/5.0+ph)+0.03*math.sin(i*1.7+ph)))
            pts.append((x,y))
        d.line(pts,fill=c,width=5)
    d.rounded_rectangle((28,606,W-28,666),12,fill=(232,244,236)); d.text((50,616),'✓  이상 징후 없음   ·   마지막 점검 16:41   ·   알람 0건',font=F(26,True),fill=(30,120,70))
    return im
def comp(base_path,quad,out,S=3):
    base=Image.open(base_path).convert('RGB'); W,H=base.size
    u=ui(); uw,uh=u.size
    q3=[(x*S,y*S) for x,y in quad]
    c=coeffs(q3,[(0,0),(uw,0),(uw,uh),(0,uh)])
    w3=u.transform((W*S,H*S),Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    m3=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m3).polygon(q3,fill=255)
    warped=w3.resize((W,H),Image.LANCZOS); m=m3.resize((W,H),Image.LANCZOS)
    a=np.asarray(base,float); w=np.asarray(warped,float); mk=np.asarray(m,float)/255
    hand=Image.new('L',(W,H),0); ImageDraw.Draw(hand).polygon([(498,572),(570,566),(580,730),(470,730),(488,640)],fill=255)
    hand=np.asarray(hand.filter(ImageFilter.GaussianBlur(2)),float)/255
    mk=mk*(1-hand)
    yy,xx=np.mgrid[0:H,0:W]
    gl=np.clip(1-((xx-200)+(yy-480)*0.6)/320,0,1)[...,None]*26
    w2=np.clip(w*0.97+gl,0,255)
    res=a*(1-mk[...,None])+w2*mk[...,None]
    Image.fromarray(res.astype('uint8')).save(out,quality=95); return out
if __name__=='__main__':
    S='C:/Users/admin/AppData/Local/Temp/claude/s/565174980756/scratchpad/'
    quad=[(217,489),(523,504),(494,715),(187,662)]
    comp(S+'cp19_img.png',quad,S+'cp19_new.png')
    im=Image.open(S+'cp19_new.png'); im.crop((100,430,620,780)).resize((1040,700)).save(S+'cp19_crop.png')
