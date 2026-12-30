#include "wkc2.h"
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int s); void fn_00c86700(void* a, int n, int s); void fn_00c86b30(void* p, int v, int n); }
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } hkBool() {} };
struct BO { virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 ms, rc; RO() : rc(1) {} virtual ~RO() {} void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 44); c->ms = n; return c; } void operator delete(void* p) { RO* b = (RO*)p; TM->de(p, b->ms, 44); } void rm() __asm__("fn_00c922e8"); };
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, cp() * sizeof(T), 24); }
 Ar(int k) : d(0), n(0), c(0x80000000) { ss(k); } Ar(int k, const T& v) : d(0), n(0), c(0x80000000) { ss(k); fn_00c86b30(d, 0, k * sizeof(T)); } int cp() const { return c & 0x3fffffff; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int gs() const { return n; }
 void pb(const T& t) { if (n == cp()) fn_00c86620(this, sizeof(T)); d[n++] = t; }
 T& eo() { if (n == cp()) fn_00c86620(this, sizeof(T)); return d[n++]; }
 void rs(int k) { if (cp() < k) { const int z = cp() * 2; fn_00c86700(this, k < z ? z : k, sizeof(T)); } }
 void ss(int k) { rs(k); n = k; } };
struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40"); bool ins(u32 k, void* v) __asm__("fn_00cb92e4"); int fnd(u32 k) const __asm__("fn_00cb8954"); u32 gv(int i) const { return ((const u32*)d)[i * 2 + 1]; } bool ok(int i) const { return i <= h; } };
struct Co; struct Rb;
struct Da : RO { u32 u; virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual int ty() const; };
struct Ch : RO { u32 u; Da* d; };
struct Li { int st; int n; Co* pw; };
struct Tg { Da* c; int ix; };
struct Rc { Da* c; int ix; int li; };
struct Cf { hkBool a, b; };
struct Pr { Rb* a; Rb* b; };
struct Mp : RO { Ar<Li> l; Ar<Tg> t; Ar<Ch*> c; };
int fcc(const Ar<Co*>& a, Rb* x, Rb* y, Ar<Rb*>& e, Ar<Co*>& o) __asm__("fn_00f41398");
Ch* mkc(const Ar<Co*>& a, hkBool b) __asm__("fn_00f42038");
Co* cvp(Co* c) __asm__("fn_00f02a38");
#define ER(L, I, M) { char bf[512]; Oss os(bf, 512); os << M; g_01558b94->ms(1, I, bf, "Constraint/Chain/hkpPoweredChainMapper.cpp", L); }
Mp* xg(Cf cf, const Ar<Co*>& a, const Ar<Pr>& p, Ar<Co*>* un) __asm__("xg");
Mp* xg(Cf cf, const Ar<Co*>& a, const Ar<Pr>& p, Ar<Co*>* un) {
 Mp* m = new Mp;
 Ar<Rc> r; Ar<int> c(a.gs(), 0);
 Pm h; for (int i = 0; i < a.gs(); i++) h.ins((u32)a[i], (void*)i);
 m->l.ss(a.gs()); fn_00c86b30(&m->l[0], 0, sizeof(Li) * m->l.gs());
 for (int i = 0; i < p.gs(); i++) {
  Ar<Rb*> e; Ar<Co*> o;
  if (fcc(a, p[i].a, p[i].b, e, o) == 1) { ER(68, 0xabbaaa88, "Cannot find a chain of constraints linking one of the entity pairs."); m->rm(); return 0; }
  Ch* ch = mkc(o, cf.b);
  if (!ch) { ER(78, 0xabbaddaa, "Failed to build a chain."); m->rm(); return 0; }
  m->c.pb(ch);
  for (int j = 0; j < o.gs(); j++) {
   const int it = h.fnd((u32)o[j]);
   if (!h.ok(it)) { ER(93, 0xabba99dd, "Internal error."); ch->rm(); m->rm(); return 0; }
   const int k = h.gv(it);
   Li& l = m->l[k]; Rc* const q_ = &r.eo(); Rc& q = *q_; q.li = k; c[k]++;
   if (ch->d->ty() != 102) { ER(108, 0xabba9d6d, "Internal error; invalid chain type."); ch->rm(); m->rm(); return 0; }
   q.c = ch->d; q.ix = j;
   if (cf.a && !l.pw) l.pw = cvp(o[j]);
  }
 }
 int s = 0; for (int i = 0; i < m->l.gs(); i++) { m->l[i].st = s; s += c[i]; m->l[i].n = 0; }
 m->t.ss(s);
 for (int i = 0; i < r.gs(); i++) { const Rc& q = r[i]; Li& l = m->l[q.li]; Tg& t = m->t[l.st + l.n]; t.c = q.c; t.ix = q.ix; l.n++; }
 if (un) { for (int i = 0; i < m->l.gs(); i++) { if (m->l[i].n == 0) un->pb(a[i]); } }
 return m; }
int z1[sizeof(Mp) == 44 ? 1 : -1];
// as .xg 00f2a4f0
