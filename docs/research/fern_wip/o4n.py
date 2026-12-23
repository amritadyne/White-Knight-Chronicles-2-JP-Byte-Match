import o4m; from o4m import *
OM=dict(C); C.clear()
for a,k in (('00d140f0','1'),('00d13748','0')):
  C[a]=[]
  b='Hk<void*>& x = a; for (int i = 0; i < x.n; i++) fn_00c922e8(x[i]); Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); %s'
  tl='tls_00bdd1b0_0.f_0'
  for i,pp in enumerate(('if (p && own) fn_00c90708(%s, p);'%tl,'if (p != 0 && own != 0) { u32 h = %s; fn_00c90708(h, p); }'%tl)):
   for j,ch in enumerate((
    'struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO() {} DEL };\nstruct X : RO { virtual void f(); };\nstruct T : X {',
    'struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} DEL };\nstruct X : RO { virtual ~X() {} };\nstruct T : X {',
    'struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} DEL };\nstruct T : RO {',
    'struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} DEL };\nstruct X : RO { virtual ~X() {} };\nstruct Y : X { virtual ~Y() {} };\nstruct T : Y {',
    'struct B0 { virtual ~B0() {} u16 size; s16 refs; DEL };\nstruct RO : B0 { virtual ~RO() {} };\nstruct X : RO { virtual ~X() {} };\nstruct Y : X { virtual ~Y() {} };\nstruct T : Y {',
    'struct B0 { virtual ~B0() {} u16 size; s16 refs; DEL };\nstruct X : B0 { u8 own; void* p; virtual ~X() {} };\nstruct T : X {',
    'struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; virtual ~RO() {} DEL };\nstruct X : RO { u8 own; void* p; virtual ~X() {} };\nstruct T : X {',
    )):
    ch=ch.replace('DEL','void operator delete(void* p) { fn_00c8f930(%s, p, ((T0*)p)->size, 5); }'%tl).replace('T0*','B0*' if 'struct B0 { virtual ~B0() {} u16' in ch else 'RO*')
    C[a].append((f'{i}{j}',W+TL+RR+HK1+ch+(' int z;' if 'u8 own' in ch else ' u8 own; void* p; int z;')+' Hk<void*> a, b; virtual ~T(); };\nT::~T() { '+b%pp+' }\n// as ._ZN1TD%sEv %s\n'%(k,a)))
a='00f29e60'
C[a]=[(f'{i}{j}{m}',W+TL+RR+HK1+'struct E { int a, b; void* p; void rm() { if (p) fn_00c922e8(p); } };\nstruct RC { void* p; ~RC() { if (p) fn_00c922e8(p); } };\nstruct F8 { int a, b; };\n'+bb+'Hk<E> a; Hk<F8> c; Hk<void*> b; virtual ~T(); };\nT::~T() { Hk<E>& x = a; %s Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); }\n// as ._ZN1TD1Ev %s\n'%(b,a)) for i,b in enumerate(('for (int i = 0; i < x.n; i++) if (x[i].p) fn_00c922e8(x[i].p);','for (int i = 0; i < x.n; i++) x[i].rm();','for (int i = 0; i < x.n; i++) { E& e = x[i]; e.rm(); }','for (int i = 0; i < x.n; i++) { void* q = x[i].p; if (q) fn_00c922e8(q); }')) for j,bb in enumerate(('struct B { virtual ~B() {} int z; };\nstruct T : B { ',)) for m in ' ']
s=OM['00de7af0'][1][1]
C['00de7af0']=[(l,t) for l,t in (('m',s.replace('struct M : RO { int m; M(int m_) : m(m_) {} virtual ~M() {} };\nstruct T : M {','struct M : RO { virtual ~M() {} };\nstruct T : M { int m;').replace(': M(m_) {',': m(m_) {')),('n',s.replace('struct B0 { virtual ~B0() {} };\nstruct RO : B0 {','struct RO {')),('p',s.replace('q[3] = 1.0f; w = 1.0f;','w = 1.0f; q[3] = 1.0f;')),('q',s.replace('struct B0 { virtual ~B0() {} };\nstruct RO : B0 {','struct RO {').replace('q[3] = 1.0f; w = 1.0f;','w = q[3] = 1.0f;')))]
C['00f8b6d0']=[(l+k,s.replace(x,y)) for l,s in OM['00f8b6d0'] if l=='1n' for k,x,y in (('a','ND* r = h; if (r) { n--; h = r->nx; return r; } return fn_010574a4(this, 1, 57);','ND* r = h; if (r) { n--; h = r->nx; } else r = fn_010574a4(this, 1, 57); return r;'),('b','ND* r = h; if (r) { n--; h = r->nx; return r; } return fn_010574a4(this, 1, 57);','if (h) { ND* r = h; n--; h = r->nx; return r; } return fn_010574a4(this, 1, 57);'),('c','ND* r = h; if (r) { n--; h = r->nx; return r; } return fn_010574a4(this, 1, 57);','ND* r; if (h) { r = h; n--; h = r->nx; } else r = fn_010574a4(this, 1, 57); return r;'))]
s=OM['00af79bc'][0][1]
C['00af79bc']=[(k,s.replace(x,y)) for k,x,y in (('a','return stub_00af6fc8(t, x, x->t[j], q); return 0;','{ int r = stub_00af6fc8(t, x, x->t[j], q); return r; } return 0;'),('b','if (!q->a) fn_00c61740(stub_K1, stub_K2);','if (q->a) {} else fn_00c61740(stub_K1, stub_K2);'),('c','extern "C" void fn_00c61740(char*, char*);','extern "C" __attribute__((noreturn)) void fn_00c61740(char*, char*);'),('d','bool','bool'),('e',ni('int','stub_00af6fc8','T*, X*, u32, Q*'),'extern "C" int stub_00af6fc8(T*, X*, u32, Q*);\n'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,30)
    except Exception as e: print(a,'EXC',str(e)[:200])
