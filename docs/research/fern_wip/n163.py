import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8',):
  x=open(S+'/x9_%s.cpp'%a).read(); J=[(x,0)]
  P='Pr_'+a
  for nm,t,arg in (('ref','const %s& p'%P,'*p'),('refi','const %s& p'%P,'p[0]'),('int','int p','(int)p'),('s64','s64 p','(s64)p'),('u64','u64 p','(u32)p'),('bool','bool p','p'),('dflt','int p = 0',''),('ul','unsigned long p','(unsigned long)p'),('mp','const char* const* p','&p->a'),('mpn','const char* const* p','(const char* const*)p')):
      y=re.sub(r'Mp_%s\(const [^)]*\) __asm__'%a,'Mp_%s(%s) __asm__'%(a,t),x).replace('m_44(p), m_60(p)','m_44(%s), m_60(%s)'%(arg,arg))
      J.append((y,nm))
      for lp in ('if (p) { for (int i = 0; p[i].a; i++) { S(m_44, p[i].a, p[i].b); S(m_60, p[i].b, p[i].a); } }','if (p) { while (p->a) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); ++p; } }','if (p) { for (const Pr_X* q = p; q->a; ++q) { S(m_44, q->a, q->b); S(m_60, q->b, q->a); } }','for (; p && p->a; p++) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); }'):
        J.append((re.sub(r'\{ r\(p\); \}','{ '+lp.replace('X',a)+' }',y),(nm,lp)))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
D={}
for sc,n,i in sorted(R): D.setdefault(sc,[]).append(n if n==0 else (n if isinstance(n,str) else (n[0],n[1][:22])))
for k in sorted(D): print(k,D[k][:9])
