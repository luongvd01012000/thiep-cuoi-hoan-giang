# Sinh index.html từ src/template.html. Sửa nội dung thiệp trong phần "THÔNG TIN THIỆP" của template.
import os
SIDE="trai"
V={
 'trai':dict(TITLE='Thiệp mời cưới Hoàn & Giang – Nhà trai',ENV_IMG='3W7A0304',HERO_IMG='3W7A0537',FOOT_IMG='3W7A0420'),
 'gai':dict(TITLE='Thiệp mời cưới Giang & Hoàn – Nhà gái',ENV_IMG='3W7A0125',HERO_IMG='3W7A0061',FOOT_IMG='3W7A0364'),
}[SIDE]
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(os.path.join(root,'src','template.html'),encoding='utf-8').read()
V['SIDE']=SIDE; V['OG_IMG']='img/'+V['HERO_IMG']+'_s.jpg'
for k,x in V.items(): s=s.replace('{{'+k+'}}',x)
assert '{{' not in s
open(os.path.join(root,'index.html'),'w',encoding='utf-8').write(s)
print('built index.html for',SIDE)
