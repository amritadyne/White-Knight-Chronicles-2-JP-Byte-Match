from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'; b=t.replace(B0,B1); o=re.search(r'struct M0 \{.*\n',t).group(0)
J=[]
F='u32 z[68]; void* m_280; u32 q; '
import itertools
for lv in (2,3,4):
  for pl in range(lv):          # level holding the data
    for il in itertools.product(('d','i','n'),repeat=lv-1):   # dtor declared / inline / no new virtuals
      for how in range(3):
        c=''
        for i in range(lv):
          n='M%d'%i if i<lv-1 else 'Mk'; base=' : M%d'%(i-1) if i else ''
          k=il[i] if i<lv-1 else 'd'
          vt='' if k=='n' and i else ('virtual ~%s()%s virtual void m0();'%(n,';' if k=='d' else ' {}'))
          mem=('u32 zz; ' if i==0 else '')+(F if i==pl else '')
          ct='%s() { }'%n if i!=pl else ('%s() : m_280(0) { }'%n if how==0 else '%s() { m_280 = 0; }'%n if how==1 else '%s() { m_280 = 0; m_280 = 0; }'%n)
          c+='struct %s%s { %s%s %s }; '%(n,base,mem,ct,vt)
        J.append((b.replace(o,c+'\n'),(lv,pl,''.join(il),how)))
print(len(J))
ev(J,out='hp/jdi',top=7); raw(open(S+'/hp/jdi.cpp').read(),n=0,m=40)
