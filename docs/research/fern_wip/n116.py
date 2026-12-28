import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
s0=rd('o3_00c809c0')
for a,sf in (('00c7b228','D0'),('00c7c184','D1')):
  s=s0.replace('00c809c0',a); i=s.index('struct T_%s :'%a); l=s[i:s.index('\n',i)]; J=[]
  M=l.replace('T_'+a,'M_'+a).replace('virtual ~M_%s();'%a,'virtual ~M_%s() {}'%a)
  T='struct T_%s : M_%s { virtual ~T_%s(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };\nT_%s::~T_%s() {}\n'%(a,a,a,a,a)
  D='~Op_%s() { clr(); }'%a; assert D in s
  for nm,d in (('h32','~Op_%s() { u32 h = (u32)this; if (((Op_%s*)h)->p) { fn_00b2decc(((Op_%s*)h)->p); ((Op_%s*)h)->p = 0; } }'%(a,a,a,a)),
    ('h32b','~Op_%s() { u32 h = (u32)&p; void** q = (void**)h; if (*q) { fn_00b2decc(*q); *q = 0; } }'%a),
    ('h64','~Op_%s() { unsigned long long h = (u32)this; if (((Op_%s*)(u32)h)->p) { fn_00b2decc(((Op_%s*)(u32)h)->p); ((Op_%s*)(u32)h)->p = 0; } }'%(a,a,a,a)),
    ('rst','static void rs(void*& q) { if (q) { fn_00b2decc(q); q = 0; } } ~Op_%s() { rs(p); }'%a),
    ('rst2','static void rs(void** q) { if (*q) { fn_00b2decc(*q); *q = 0; } } ~Op_%s() { rs(&p); }'%a),
    ('h32c','~Op_%s() { u32 h = (u32)this; ((Op_%s*)h)->clr(); }'%(a,a))):
   for ty in ('void* p;','u32 p;','struct Zz* p;'):
    y=s.replace(D,d)
    if ty=='u32 p;' : continue
    if ty!='void* p;': y=y.replace('struct Op_%s { void* p;'%a,'struct Op_%s { struct Zz* p;'%a).replace('void*& q','struct Zz*& q').replace('void** q','struct Zz** q').replace('(void**)h','(struct Zz**)h')
    i=y.index('struct T_%s :'%a); J.append((y[:i]+M+'\n'+T,(nm,ty)))
  sy='_ZN10T_%s%sEv'%(a,sf); R=run(a,sy,J,['-O3']); keep(a,sy,'o3',R,J)
