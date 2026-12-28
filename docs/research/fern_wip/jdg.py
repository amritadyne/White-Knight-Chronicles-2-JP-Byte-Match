from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'; b=t.replace(B0,B1); st=B1[:-1].split('; ')
J=[]
for f in ('m_528','m_200','m_220','m_148','m_160','m_156','m_168.d','m_176.d','m_188.d','m_212.m_0','m_224.m_280','m_224.q','m_512.d','m_520.d'):
  for pos in range(0,11):
    if '.' in f and pos: continue
    q=st[:]; q.insert(pos,'%s = (__typeof__(%s))(u32)s'%(f,f)); J.append((t.replace(B0,'; '.join(q)+';'),(f,pos)))
P=[('Sm() : d(0), n(0), c(0x8000) {}','Sm() : d(0), n(0), c(0x8000) {}'),]
C=[('m_168()',),('m_168(s)',)]
for cls,mem in (('Sm','m_168'),('Ar','m_176'),('Ar2','m_188'),('Sm2','m_512'),('Sm3','m_520')):
  z=re.search(r' %s\(\) : [^{]*\{\}'%cls,b).group(0)
  for w in ('d = (__typeof__(d))(u32)s; d = 0;','n = (int)s; n = 0;','c = (int)s; c = %s;'%('0x8000' if cls[0]=='S' else '0x80000000')):
    J.append((b.replace(z,z+' %s(const void* s) : d(0), n(0), c(%s) { %s }'%(cls,'0x8000' if cls[0]=='S' else '0x80000000',w)).replace(': Wb(s, 1) {',': Wb(s, 1), %s(s) {'%mem),(cls,w)))
ev(J,out='hp/jdg',top=7); raw(open(S+'/hp/jdg.cpp').read(),n=0,m=40)
