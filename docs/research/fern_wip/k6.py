from k3 import *
print('-----'); fs=[]
PUT=['*(void**)p = head; head = p; ++n;','*(void**)p = head; ++n; head = p;','++n; *(void**)p = head; head = p;','N* q = (N*)p; q->next = head; head = q; n = n + 1;','N* q = (N*)p; N* h = head; q->next = h; ++n; head = q;']
B='struct B { virtual void k(); virtual ~B() { } u32 z[7]; };\nstruct M : B { };\nstruct Y : M { virtual ~Y() { } };\n'
B1='struct Y { virtual void k(); virtual ~Y() { } u32 z[7]; };\n'
B2='struct B { virtual void k(); virtual ~B() { } u32 z[7]; };\nstruct Y : B { virtual ~Y() { } };\n'
for put,b,ty,call,arg in itertools.product(PUT,(B1,B,B2),('void* p','N* p','u32 p','void* const p'),(0,1,2,3),('void*','N*')):
    hd='N*' if 'N*' in put or arg=='N*' else 'void*'
    if arg=='N*' and 'N*' not in put: continue
    T='struct N { N* next; };\nstruct TM { u32 z[9]; int max; u32 y[2]; struct FL { %s head; int n; void put(%s p) { %s } bool full(int m) const { return n >= m; } } f; void rel(void* o) { if (f.n >= max) fn_(this, 1, o, 32); else f.put((%s)o); } };\nextern __thread TM* tls;\nextern "C" void fn_00bc3a90(TM* t, int k, %s, u32 n);\n'%(hd,arg,put,arg,ty)
    T='struct TM; extern "C" void fn_00bc3a90(TM* t, int k, %s, u32 n);\n'%ty.replace('N*','void*')+T.replace('extern "C" void fn_00bc3a90(TM* t, int k, %s, u32 n);\n'%ty,'').replace('fn_(this, 1, o, 32)','fn_00bc3a90(this, 1, %so, 32)'%('(u32)' if ty=='u32 p' else ''))
    x='(u32)o' if ty=='u32 p' else 'o'
    m=['o->Y::~Y(); TM* t = tls; if (t->f.n >= t->max) fn_00bc3a90(t, 1, %s, 32); else t->f.put((%s)o);'%(x,arg),'o->Y::~Y(); tls->rel(o);','o->Y::~Y(); TM& t = *tls; if (t.f.full(t.max)) fn_00bc3a90(&t, 1, %s, 32); else t.f.put((%s)o);'%(x,arg),'void* v = o; o->Y::~Y(); TM* t = tls; if (t->f.n >= t->max) fn_00bc3a90(t, 1, %s, 32); else t->f.put((%s)v);'%(x.replace('o','v'),arg)][call]
    fs.append(T+b+'extern "C" void @(Y* o) { %s }\n'%m)
for fl in (['-O2'],['-O3','-fno-strict-aliasing','-fno-exceptions']):
  for a in ('00bdc7c0','00bdc850'): r=G(a,fs,D=24,fl=fl); print(r[3][-700:])
