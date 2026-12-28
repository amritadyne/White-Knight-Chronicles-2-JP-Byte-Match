import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
import swd,bat
a='00d173d8'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('struct Mp_%s'%a); H=x[:i]; T=bat.target(a); k=0
for pt in ('const Pr_X* p','u32 p','int p','const Pr_X& p'):
  for at,ar in (('const Pr_X*','p'),('u32','(u32)p'),('int','(int)p'),('s64','(s64)p'),('u64','(u32)p'),('const Pr_X&','*p'),('bool','p'),('u16','(u32)p'),('...','p')):
    if pt!='const Pr_X* p':
      ar={'const Pr_X*':'(const Pr_X*)p','const Pr_X&':'*(const Pr_X*)p'}.get(at,'p')
      if '&' in pt: ar=ar.replace('(const Pr_X*)p','&p').replace('*(const Pr_X*)p','p'); ar={'u32':'(u32)&p','int':'(int)&p','s64':'(s64)&p','u64':'(u32)&p','bool':'&p','u16':'(u32)&p','...':'&p'}.get(at,ar)
    use={'c':'p','u':'(const Pr_X*)p','i':'(const Pr_X*)p'}[pt[0]] if '&' not in pt else '&p'
    t='''struct Mp_X { u32 a[4]; Mp_X(%s) __asm__("fn_01056a94"); }; extern "C" void fn_01056a84(Mp_X& m, const char* k, const char* v);
struct Ba_X { virtual void v0(); u32 z[7]; Ba_X(const void* q) __asm__("fn_00cee8ac"); }; struct BR_X : Ba_X { hkArray_X<int> m_32; Mp_X m_44, m_60; void r(const Pr_X* p) { if (p) { for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } } } BR_X(%s, const void* q); virtual void v0(); };
BR_X::BR_X(%s, const void* q) : Ba_X(q), m_44(%s), m_60(%s) { r(%s); }
'''%(at,pt,pt,ar,ar,use)
    k+=1; s=H+t; s=s.replace('_X','_'+a)
    sy='_ZN11BR_%sC1E%sPKv'%(a,{'c':'PK11Pr_'+a,'u':'j','i':'i'}[pt[0]] if '&' not in pt else 'RK11Pr_'+a)
    r=swd.compf(sy,k,s,HF); print(pt,at, 'x '+str(swd.ERR)[-120:] if r=='x' else (bat.sc(T,r[1]),[q for q in r[1] if 'r4,' in q][:5]))
