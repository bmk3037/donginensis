import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from tablet_comp import coeffs
import ui_scr
D='C:/Users/admin/Desktop/컴퓨터(클로드)/마케팅/회사자료/회사소개서_홈페이지_사진/PLC_HMI_프로그램_실제작화/'
base=Image.open(D+'pg1.png').convert('RGB'); W,H=base.size
S=3
def put(base,ui,quad,inset=3):
    cx=sum(x for x,_ in quad)/4; cy=sum(y for _,y in quad)/4
    q=[(x+(inset if x<cx else -inset),y+(inset if y<cy else -inset)) for x,y in quad]
    q3=[(x*S,y*S) for x,y in q]; uw,uh=ui.size
    c=coeffs(q3,[(0,0),(uw,0),(uw,uh),(0,uh)])
    w3=ui.transform((W*S,H*S),Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    m3=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m3).polygon(q3,fill=255)
    w=np.asarray(w3.resize((W,H),Image.LANCZOS),float); m=np.asarray(m3.resize((W,H),Image.LANCZOS),float)/255
    a=np.asarray(base,float)
    # 화면 밝기: 실제 모니터처럼 약간 낮추고 위쪽에 옅은 반사
    yy,xx=np.mgrid[0:H,0:W]
    top=min(y for _,y in quad); bot=max(y for _,y in quad)
    g=np.clip(1-(yy-top)/(0.9*(bot-top)),0,1)[...,None]*14
    w=np.clip(w*0.94+g,0,255)
    return Image.fromarray((a*(1-m[...,None])+w*m[...,None]).astype('uint8'))
L=[(330,355),(863,355),(863,652),(335,656)]; R=[(886,355),(1408,356),(1404,654),(887,653)]
im=put(base,ui_scr.ladder(),L); 
base=im; im=put(base,ui_scr.hmi_edit(),R)
im.save(D+'pg1_합성.png'); im.save('pg1_comp.png')
im.crop((250,300,1450,700)).save('pg1_crop.png')
