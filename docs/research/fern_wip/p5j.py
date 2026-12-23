import p5i; from p5i import *
PI=dict(C); C.clear()
for a in ('00d82aa8','00d83850'):
  s=PI[a][0][1].replace('n = k; z = 1; p = (O**)fn_00c8f588(tls_00bdd1b0_0.f_0, k * 4, 40);','p = (O**)fn_00c8f588(tls_00bdd1b0_0.f_0, k * 4, 40); n = k; z = 1;')
  C[a]=[('a',s),('b',s.replace('struct A1 {','struct Ar { O** p; int n; u8 x, y, z; Ar(O** o, int k) { p = (O**)fn_00c8f588(tls_00bdd1b0_0.f_0, k * 4, 40); n = k; z = 1; cpw(p, o, k * 4); } O*& operator[](int i) { return p[i]; } };\nstruct A1 {').replace('struct T { u8 a, b; s16 c; int d; s16 e, f; int g, h; O** p; int n; u8 x, y, z;','struct W0 { u8 a, b; s16 c; int d; s16 e, f; int g; W0() : a(1), b(1), c(0), d(0), e(0), f(1), g(0) {} };\nstruct W1 : W0 { int h; vf w; }; struct W2 { u8 a, b; s16 c; int d; s16 e, f; int g; int h; };\nstruct T : W2 { Ar p;').replace('p = (O**)fn_00c8f588(tls_00bdd1b0_0.f_0, k * 4, 40); n = k; z = 1; cpw(p, o, k * 4); for','for').replace('T::T(O** o, int k, const vf& r) {','T::T(O** o, int k, const vf& r) : p(o, k) {').replace('y = 0; x =','p.y = 0; p.x =') )]
s=PI['00edf9c0'][0][1].replace('fn_01056b84(void*, void*, float)','fn_01056b84(void*, float, void*)').replace('c + 304, c + 240, f','c + 304, f, c + 240')
C['00edf9c0']=[(l+k,t) for l,u in (('a',s),('b',s.replace('p.b + *(s8*)(p.b + 16)','*(s8*)(p.b + 16) + p.b'))) for k,t in (('r',u.replace('push(T x) {','push(const T& x) {')),('s',u.replace('push(T x) {','push(const T& x) {').replace('if (*v > 7) continue; if (*v == 0) { *v = 1; fn_01056b84(c + 304, f, c + 240); }','int k = *v; if (k > 7) continue; if (k == 0) { *v = 1; fn_01056b84(c + 304, f, c + 240); }')))]
s=PI['00e7aee8'][1][1]
i=s.index('char* c = b->d;'); 
s=s.replace('char* c = b->d; char* e = c + b->n; while (c < e) {','char* c = b->d; char* e = (char*)b + (b->n + 16); do {').replace('(vf)vec_splat_s32(0)','(vf){0.0f, 0.0f, 0.0f, 0.0f}')
j=s.rindex('} } }'); s=s[:j]+'} } while (c < e); }'+s[j+5:]
C['00e7aee8']=[('a',s),('b',s.replace('Bk* b = (*t)[0]; int k = 1; for (;; b = (*t)[k++]) {','for (int k = 0;;) { Bk* b = (*t)[k++];'))]
s=PI['00e0bed8'][0][1].replace('T* u = t; u->v','t->v')
for f in ('fn_00e425a4','fn_00e38950','fn_00e01b80','fn_00e3e358','fn_00e3d648','fn_00e3c820'): pass
s=s.replace('void fn_00e425a4(void*, void*);','').replace('void fn_00e38950(void*, void*);','').replace('void fn_00e01b80(void*);','').replace('extern "C" { void fn_00c91ca4',ni('void','stub_00e425a4','void*, void*')+ni('void','stub_00e38950','void*, void*')+ni('void','stub_00e01b80','void*')+'extern "C" { void fn_00c91ca4').replace('fn_00e425a4(t','stub_00e425a4(t').replace('fn_00e38950(t','stub_00e38950(t').replace('fn_00e01b80(o','stub_00e01b80(o')
C['00e0bed8']=[('a',s),('b',s.replace('t->v.push(o);','ad(t->v, o);')),('c',s.replace('t->lk + t->pl','t->busy()').replace('Hk<O*> v; };','Hk<O*> v; int busy() { return lk + pl; } };')),('d',s.replace('t->lk++;','t->lock();').replace('--t->lk == 0','t->un() == 0').replace('Hk<O*> v; };','Hk<O*> v; void lock() { lk++; } int un() { return --lk; } };')),('e',s.replace('char c; char y[7]; int st; char x[96]; Hk<O*> v; };','char c; char y[7]; int st; char x[96]; Hk<O*> v; O* go(O* o); };').replace('extern "C" O* fn_00e0bed8(T* t, O* o) {','O* T::go(O* o) { T* t = this;').replace('.fn_00e0bed8 ','._ZN1T2goEP1O '))]
s=PI['00ca9c70'][0][1].replace('n = R1::m = c.n;','R1::n = c.n; R1::m = c.n;').replace('fn_00c97b60(void*, int, void*, int)','fn_00c97b60(void*, int, void*, u32)').replace('b, m);','b, T::m);').replace('fn_00c97b60(p, n,','fn_00c97b60(p, R1::n,')
C['00ca9c70']=[('a',s),('b',s.replace('q[i] = new Y(c.sz);','q[i] = new Y(c.sz * 1);').replace('for (int i = 0; i < c.n; i++)','const Cf* z = &c; for (int i = 0; i < z->n; i++)')),('c',s.replace('static void* operator new(unsigned int) { return tls_00bdd1b0_0.f_0->al(4, 22); }','static void* operator new(unsigned int) { MM* m = tls_00bdd1b0_0.f_0; return m->al(4, 22); }')),('d',s.replace('ND* al(int k, int s) { FL& g = f[k]; ND* r = g.h; if (r) { g.n--; g.h = r->nx; return r; }','ND* al(int k, int s) { ND* r = f[k].h; if (r) { f[k].n--; f[k].h = r->nx; return r; }'))]
s=PI['00e29a98'][0][1]
C['00e29a98']=[(str(k),s.replace('R* r = (R*)(p + 16); r->off = p + 32 - (char*)r;',x)) for k,x in enumerate(('R* r = (R*)(p + 16); r->off = (u32)(p + 32) - (u32)r;','u32 a = (u32)p + 16; u32 b = (u32)p + 32; R* r = (R*)a; r->off = b - a;','R* r = &((H*)p)->r; r->off = ((H*)p)->d - (char*)r;','R* r = &((H*)p)->r; r->off = (u32)((H*)p)->d - (u32)r;'))]
C['00e29a98']=[(l,t.replace('static inline void ini','struct H { int z[4]; R r; int y; char d[4]; };\nstatic inline void ini')) for l,t in C['00e29a98']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,70)
    except Exception as e: print(a,'EXC',str(e)[:200])
