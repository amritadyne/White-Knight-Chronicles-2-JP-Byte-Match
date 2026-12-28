from hv3b import *
b=open(S+'/hp/v_00de1b38.cpp').read()
V=[]
ix={'a':('zz','zz')}
E='m_96[z * m_16 + x]'
ix={'0':(E,E),'1':(E,'m_96[x + z * m_16]'),'2':(E,'m_96.d[x + m_16 * z]'),'3':(E,'*(m_96.d + x + z * m_16)'),'4':(E,'*(m_96.d + z * m_16 + x)'),'5':(E,'at(x, z)'),'6':(E,'at2(x, z)'),'7':(E,'at3(x, z)'),'8':(E,'(&m_96[x])[z * m_16]'),'9':(E,'(&m_96[z * m_16])[x]')}
H1='SF(const Hf* p);'
fn=(H1,'float& at(int x, int z) { return m_96[x + z * m_16]; } float& at2(int x, int z) { return m_96[z * m_16 + x]; } float& at3(int x, int z) { const int i = x + z * m_16; return m_96[i]; } '+H1)
C='Hf(const Hf* p) : Sh(13) { m_29 = false; }'
print(C in b)
cs={'0':[(C,C)],'1':[(C,'Hf(const Hf* p) : Sh(13), m_29(false) { }')],'2':[(C,'Hf(const Hf* p) : Sh(13) { }'),('m_16 = p->m_16; m_20 = p->m_20;','m_16 = p->m_16; m_29 = false; m_20 = p->m_20;')],
 '3':[(C,'Hf(const Hf* p) : Sh(13) { m_16 = p->m_16; m_20 = p->m_20; m_29 = false; }'),('m_16 = p->m_16; m_20 = p->m_20; m_108','m_108')],
 '4':[(C,'Hf(const Hf* p) : Sh(13), m_16(p->m_16), m_20(p->m_20), m_29(false) { }'),('m_16 = p->m_16; m_20 = p->m_20; m_108','m_108')],
 '5':[(C,'Hf(const Hf* p) : Sh(13) { }'),('Ar<float> m_96; hkBool m_108;','Ar<float> m_96; hkBool m_108;'),('m_16 = p->m_16; m_20 = p->m_20;','m_29 = false; m_16 = p->m_16; m_20 = p->m_20;')],
 '6':[(C,'Hf(const Hf* p) : Sh(13) { }'),('m_16 = p->m_16; m_20 = p->m_20;','m_16 = p->m_16; m_20 = p->m_20; m_29 = hkBool(false);')]}
import re
ad=re.search(r'Ar\(\) (\{[^}]*\}|: d[^{]*\{\})',b).group(0)
for a,(o,n) in ix.items():
  for c,ps in cs.items():
    for m,ar in perms(): V.append((a+c+m,(o,n),fn,(ad,ar[1]),*ps))
go('00de1b38',b,V,m=60,sh=0); raw(open(S+'/hp/v_00de1b38.cpp').read(),n=0,m=40)
