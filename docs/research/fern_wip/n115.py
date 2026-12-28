import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
for a,sf in (('00c7b228','D0'),('00c7c184','D1')):
  x=open(S+'/x9_00c7b228.cpp').read().replace('00c7b228',a); J=[]
  for mb in ('{ m2.clr(); }','{ Op_%s& o = m2; o.clr(); }'%a,'{ if (m2.p) { fn_00b2decc(m2.p); m2.p = 0; } }','{ m2.cl2(); }'):
    for tb in ('{}','{ m2.clr(); }'):
      for md in (0,1,2):
        y=x.replace('virtual ~M_%s() {}'%a,'virtual ~M_%s() %s'%(a,mb if md!=2 else '{}')).replace('T_%s::~T_%s() {}'%(a,a),'T_%s::~T_%s() %s'%(a,a,tb if md!=2 else mb)).replace('void clr() { if (p) { fn_00b2decc(p)','void cl2() { u32 q = (u32)&p; if (*(void**)q) { fn_00b2decc(*(void**)q); *(void**)q = 0; } } void clr() { if (p) { fn_00b2decc(p)')
        if md==1: y=y.replace('~Op_%s() { clr(); }'%a,'~Op_%s() { cl2(); }'%a)
        J.append((y,(mb,tb,md)))
  sy='_ZN10T_%s%sEv'%(a,sf); R=run(a,sy,J,['-O3']); keep(a,sy,'o3',R,J)
a='00fd54ac'; x=open(S+'/x9_00fd54ac.cpp').read(); i=x.index('void unk_00fd54ac::i('); J=[]
for st in ('q.setSize(k);','q.reserve(k); q.n = k;','setS(q, k);'):
 for ar in ('hkArray<double>& q = a;','hkArray<double>* const qp = &a; hkArray<double>& q = *qp;'):
  for mx in ('int m = max2(k0, 2);','int m = k0 < 2 ? 2 : k0;','int m = k0; if (m < 2) m = 2;','int m = max2(2, k0);','int k = k0; int m = max2(k, 2);','int m = 2 > k0 ? 2 : k0;'):
   for o in (0,1):
     bd=(ar+' '+mx if o else mx+' '+ar)+' '+st.replace('k)','m)').replace('= k','= m')+' int* p = (int*)q.d; p[1] = 0; p[0] = 0x7fffffff; ((int*)q.d)[0] = 0x7fffffff; ((int*)q.d)[2] = 0x7fffffff;'
     J.append((x[:i]+'static inline void setS(hkArray<double>& a, int k) { a.reserve(k); a.n = k; }\nvoid unk_00fd54ac::i(int k0) { %s }\n'%bd,(st,ar[:20],mx,o)))
     J.append((x[:i]+'static inline void setS(hkArray<double>& a, int k) { a.reserve(k); a.n = k; }\nextern "C" void fn_00fd54ac(hkArray<double>& a, int k0) { %s }\n'%bd,(st,ar[:20],mx,o,'C')))
sy='_ZN12unk_00fd54ac1iEi'; R=run(a,sy,J,HF); 
if R[0][0]: R=run(a,'fn_00fd54ac',J,HF); sy='fn_00fd54ac'
keep(a,sy,'hk3',R,J)
