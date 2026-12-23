from dt98 import *
PUT='if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22);'
FM='extern "C" { void fn_00c8e590(void*, int, void*, int); }\nstruct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };\nstruct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { '+PUT+' } };\n'
C=CS('fn').replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')
CD={'v':'CLS','void*tls':''}
def ros(cls):
  TP=TL.replace('extern __thread tlsr tls_00bdd1b0_0','extern __thread Mem0* tls_p').replace('struct tlsr { void* f_0; };\n','struct Mem0;\n')
  yield 'rof',TL,RO.replace('CLS',str(cls))
  yield 'long',TL,RO.replace('CLS',str(cls)).replace('void*, void*, int, int','void*, void*, long, int')
  yield 'u32p',TL,RO.replace('CLS',str(cls)).replace('fn_00c8f930(void*, void*','fn_00c8f930(u32, void*').replace('(tls_00bdd1b0_0.f_0','((u32)tls_00bdd1b0_0.f_0')
  yield 'meth',TL,'struct MM { void m(void*, int, int) __asm__(".fn_00c8f930"); };\nstruct RO { u16 size; s16 refs; virtual ~RO() {} void operator delete(void* p) { ((MM*)tls_00bdd1b0_0.f_0)->m(p, ((RO*)p)->size, %d); } };\n'%cls
  yield 'sz',TL,RO.replace('CLS',str(cls)).replace('void operator delete(void* p) { ','void operator delete(void* p) { u32 s = ((RO*)p)->size; ').replace('((RO*)p)->size, ','s, ')
  yield 'novirt',TL,'struct RO { u16 size; s16 refs; virtual ~RO(); void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, %d); } };\ninline RO::~RO() {}\n'.replace('struct RO','extern "C" void fn_00c8f930(void*, void*, int, int);\nstruct RO',1)%cls
  yield 'raw',TL,RO.replace('CLS',str(cls)).replace('((RO*)p)->size','((u16*)p)[2]')
  yield 'base',TL,('struct RB0 { void operator delete(void* p); };\n'+RO.replace('CLS',str(cls))).replace('struct RO','struct RO : RB0')
if __name__=='__main__':
  flags(HK)
  a='00c9194c'; it=[]
  for n,tl,ro in ros(1):
   for m in MID:
    for ex in ('','Q'):
     x='struct D : '+MID[m][0]+' { int w[4]; Cs l; virtual ~D(); };\nD::~D() {}\n' if not ex else 'struct Dx : '+MID[m][0]+' { int w[4]; Cs l; virtual ~Dx() {} };\nstruct D : Dx { virtual ~D(); };\nD::~D() {}\n'
     it.append((n+m+ex,hd(0,0)+tl+ro+MID[m][1]+CS('fn')+x+'// as ._ZN1DD0Ev '+a+'\n'))
  r=sweep(a,it,4); show(a,r[0][2],20)
  a='00e87c74'; it=[]
  for n,tl,ro in ros(34):
   for m in ('m','e'):
     it.append((n+m,hd(2,0)+tl+FM+ro+MID[m][1]+C+'struct D : '+MID[m][0]+' { int w[2]; Cs* l; virtual ~D(); };\nD::~D() { if (l) { delete l; l = 0; } }\n// as ._ZN1DD0Ev '+a+'\n'))
  r=sweep(a,it,4); show(a,r[0][2],20)
