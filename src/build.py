# Sinh 2 thiệp: nha-trai/ và nha-gai/ từ src/template.html
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t=open(os.path.join(root,'src','template.html'),encoding='utf-8').read()
BASE="https://luongvd01012000.github.io/thiep-cuoi-hoan-giang/img/"
sides={
 'nha-trai':dict(SIDE='trai',TITLE='Thiệp mời cưới Hoàn & Giang – Nhà trai',ENV_IMG='3W7A0304',HERO_IMG='3W7A0537',FOOT_IMG='3W7A0420'),
 'nha-gai':dict(SIDE='gai',TITLE='Thiệp mời cưới Giang & Hoàn – Nhà gái',ENV_IMG='3W7A0125',HERO_IMG='3W7A0061',FOOT_IMG='3W7A0364'),
}
for d,v in sides.items():
    s=t
    v['OG_IMG']=BASE+v['HERO_IMG']+'_s.jpg'
    for k,x in v.items(): s=s.replace('{{'+k+'}}',x)
    assert '{{' not in s
    os.makedirs(os.path.join(root,d),exist_ok=True)
    open(os.path.join(root,d,'index.html'),'w',encoding='utf-8').write(s)
    print('built',d)
