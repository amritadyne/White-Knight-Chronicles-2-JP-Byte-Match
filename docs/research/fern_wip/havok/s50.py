import sys,re
from so import solve
w=sys.argv[1]
if w=='1':
  solve('010135dc','xg','''extern "C" void fn_010572f4(void*, int); struct Aq { <TT>* d; int n; int c; int cap() const { return c & 0x3fffffff; } void pu(<TP> t) { if (n == cap()) fn_010572f4(this, 4); <PB> } }; struct K1 { u32 z[6]; <TT> m_24; <TT> m_28; void f(Aq& a) <CN> __asm__("xg"); }; void K1::f(Aq& a) <CN> { a.pu(m_24); a.pu(m_28); }''',TT=['u32','void*'],TP=['const <TT>&','<TT>'],PB=['d[n++] = t;','<TT>* p = d; int k = n; p[k] = t; n = k + 1;','int k = n; d[k] = t; n = k + 1;'],CN=['','const'])
if w=='2':
  solve('00d820e0','xg','''struct Tr { char z[20]; int m_20; char y[52]; int m_76; char x[16]; }; int wl(u32 key, const void* s, <FT> f, u16& o) __asm__("fn_00da39f8");
struct Ex { char z[20]; hkBool m_20; char y[155]; int m_176; Ar<Tr> m_180; u32 x[2]; Ar<u16> m_200; hkEnu m_212; <RT> f(const void* s, int t) __asm__("xg"); }; 
<RT> Ex::f(const void* s, int t) { <N0> <AA> <FF> <OT> ok = 0; int b = 0; for (int p = 0; p < m_180.n; p++) { int t_; <LP> } m_212.m = t; m_20 = true; return <RV>; }'''.replace('hkEnu m_212','struct { u8 m; } m_212'),
  FT=['u32','int'],OT=['int','u32','bool','u8'],RT=['bool','int','u32','u8'],N0=['int n = 0; for (int i = 0; i < m_180.n; i++) { m_180.d[i].m_76 = n; n += m_180.d[i].m_20; }','int n = 0; for (int i = 0; i < m_180.size(); i++) { m_180[i].m_76 = n; n += m_180[i].m_20; }'],
  AA=['Ar<u16>& v = m_200; if (v.cap() < n) v.rs(n, 2); v.ss(n);','if (m_200.cap() < n) m_200.rs(n, 2); m_200.ss(n);'],FF=['const int q = (t == 5) ? 0 : 1;'],BA=['b = t_ + b; __asm__("" : "+r"(b));'],RV=['ok','ok & 1','ok != 0','(bool)ok','ok == 1','(ok ? true : false)'],
  LP=['for (t_ = 0; t_ < m_180[p].m_20; t_++) { const u32 k = (p << (32 - m_176)) | t_; if (wl(k, s, q, <VV>[b++]) == 1) ok = 1; }','for (t_ = 0; t_ < m_180[p].m_20; t_++, b++) { const u32 k = (p << (32 - m_176)) | t_; if (wl(k, s, q, <VV>[b]) == 1) ok = 1; }','for (t_ = 0; t_ < m_180[p].m_20; t_++) { const u32 k = (p << (32 - m_176)) | t_; if (wl(k, s, q, <VV>[b]) == 1) ok = 1; b++; }'],VV=['m_200','m_200.d'])
if w=='3':
  solve('01015530','xg','''struct Sy { u32 z[3]; int m_12; }; struct Bo { const Sy* m_0; }; struct Cp { const Bo* m_0; u32 z[3]; const Bo* m_16; }; struct Eh { char z[11]; u8 m_11; }; struct Ag : Eh { }; extern "C" <R1> fn_01057904(const Cp* c, const void* x, <A3> e);
<R2> xg_(const Cp* c, const void* x, <P3> e_) __asm__("xg"); <R2> xg_(const Cp* c, const void* x, <P3> e_) { <E0> <R1> const r = fn_01057904(c, x, <C3>); <BB> return <RR>; }''',R1=['u32','void*'],R2=['void*','u32','Eh*'],RR=['(<R2>)r','r'],A3=['u32','Eh*','Eh&','void*'],P3=['Eh*','Ag*','u32','Eh&'],E0=['Eh* const e = (Eh*)e_;','Eh* const e = e_;','Eh* const e = &e_;'],C3=['(u32)e','e','*e','e_','(u32)e_'],BB=['e->m_11 &= ~0xf; if (c->m_0->m_0->m_12 == 2) e->m_11 |= 5; if (c->m_16->m_0->m_12 == 2) e->m_11 |= 10;'])
if w=='4':
  import random
  n={0:'00e87250',1:'00e87b68',2:'00e87138',3:'00e871c0',4:'00e87050',5:'00e870c8',10:'00e87340',11:'00e875c8'}
  def ss(o): return ' '.join('f.a = true;' if x==48 else 'f.b = false;' if x==49 else 'f.c = false;' if x==50 else 'f.v[%d] = %s;'%(x,'fn_'+n[x] if x in n else '0') for x in o)
  random.seed(int(__import__('os').environ.get('SD','1'))); O=set()
  while len(O)<1500:
    r=[9,6,7,8,48,49,50]; random.shuffle(r)
    if r.index(6)>r.index(7) or r.index(7)>r.index(8): continue
    k=random.randrange(8); O.add(tuple(r[:k]+[0,11,10,2,3,4,5,1]+r[k:]))
  O=sorted(set(O))
  solve('00e8750c','xg','''typedef void Fn(); extern "C" { %s } struct Af { Fn* v[12]; <TY> a, b, c; };
struct Di { int rg(const Af& r, int a, int b) __asm__("fn_00d7ad00"); }; void xg_(Di* d, int a, int b) __asm__("xg"); void xg_(Di* d, int a, int b) { Af f; <BB> d->rg(f, a, b); }'''%' '.join('Fn fn_%s;'%x for x in n.values()),TY=['hkBool'],BB=[ss(o) for o in O])
if w=='5':
  solve('00d7f3c0','xg','''struct Cd { void* m_0; u32 m_4; u32 m_8; const Cd* m_12; }; struct V2_ { V4 a, b; <OP> }; struct Lp : V2_ { const Cd* m_32; const Cd* m_36; }; struct Pp : V2_ { const Cd* m_32; u32 m_36; const Cd* m_40; u32 m_44; }; static inline const Cd* rt(const Cd* c) { while (c->m_12) c = c->m_12; return c; }
struct T5 { <Z0> Ar<Pp> m_16; void f(const Lp& l) __asm__("xg"); }; void T5::f(const Lp& l) { <EX> <CO> p.m_32 = rt(l.m_32); p.m_36 = l.m_32->m_4; p.m_40 = rt(l.m_36); p.m_44 = l.m_36->m_4; }''',Z0=['u32 z[4];','virtual void v0(); u32 z[3];'],EX=['Pp& p = m_16.ex2();','Pp& p = m_16.ex();','Ar<Pp>& v = m_16; Pp& p = v.ex2();'],OP=['','void operator=(const V2_& o) { a = o.a; b = o.b; }'],CO=['p.a = l.a; p.b = l.b;','static_cast<V2_&>(p) = l;','V2_& q = p; q = l;','const V2_& q = l; p.a = q.a; p.b = q.b;'])
if w=='6':
  solve('00d13dc0','xg','''struct Sb; <SF> struct Nx { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual const char* gn(char* b) const; virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual const Nx* pr() const; <MF> void g(Sb* s) const __asm__("xg"); };
<IN> void Nx::g(Sb* s) const { const Nx* const p = pr(); if (p) p->g(s); char b[<BN>]; const char* const n = gn(b); ap(s, "/"); ap(s, n); }''',BN=['32','20','24'],MF=[''],IN=['','inline __attribute__((used))'],SF=['void ap(Sb* s, const char* t) __asm__("fn_00c87e9c");'])
if w=='7':
  n={0:'01015530',11:'010155c0',10:'00e87340',1:'00e87b68',2:'00e87138',3:'00e871c0',4:'00e87050',5:'00e870c8'}
  def ss(o): return ' '.join('f.a = true;' if x==48 else 'f.b = true;' if x==49 else 'f.c = false;' if x==50 else 'f.v[%d] = %s;'%(x,'fn_'+n[x] if x in n else '0') for x in o)
  import random; random.seed(int(__import__('os').environ.get('SD','1'))); O=set()
  while len(O)<1500:
    r=[9,6,7,8,48,49,50]; random.shuffle(r)
    if r.index(6)>r.index(7) or r.index(7)>r.index(8): continue
    k=random.randrange(8); O.add(tuple(r[:k]+[0,11,10,2,3,4,5,1]+r[k:]))
  O=sorted(O)
  solve('01015438','xg','''typedef void Fn(); extern "C" { %s } struct Af { Fn* v[12]; hkBool a, b, c; }; extern "C" void fn_010578d4(<DT> d, const Af* r, int a, int b);
void xg_(<DT> d) __asm__("xg"); void xg_(<DT> d) { Af f; <BB> fn_010578d4(d, &f, 2, 17); f.c = true; fn_010578d4(d, &f, 17, 2); }'''%' '.join('Fn fn_%s;'%x for x in n.values()),DT=['void*'],BB=[ss(o) for o in O])
if w=='8':
  solve('00e71f80','xg','''template<class T> struct Aq : Ar<T> { void pu(const T& t) { if (this->n == this->cap()) this->rm(sizeof(T)); this->d[this->n++] = t; } }; struct Tk { u32 z[4]; Aq<V4> m_16; Aq<int> m_28; }; struct Ks { u32 x; Tk* m_4; u32 y[2]; hkBool m_16[3]; hkBool m_19[3]; int f(const V4& p, int k) __asm__("xg"); };
int Ks::f(const V4& p, int k) { <PA> <PB> <N1> <PC> <FL> return n; }''',PA=['m_4->m_28.pu(5);','{ int t_ = 5; m_4->m_28.pu(t_); }'],PB=['m_4->m_28.pu(k);'],N1=['int n = m_4->m_16.size();','const int n = m_4->m_16.n;'],PC=['m_4->m_16.pu(p);','m_4->m_16.ex2() = p;','Aq<V4>& v = m_4->m_16; v.pu(p);'],FL=['m_16[k] = true; m_19[k] = true;','m_19[k] = true; m_16[k] = true;'])
