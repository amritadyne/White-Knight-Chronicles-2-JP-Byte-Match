#include "wkc2.h"
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int s); void fn_00c86700(void* a, int n, int s); }
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct hkB { char v; hkB(bool b) : v(b) {} operator bool() const { return v != 0; } };
enum HR { OK, FL };
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} Ar(T* p, int k, int m) : d(p), n(k), c(m) {} ~Ar() { if (c >= 0) TM->de(d, cp() * sizeof(T), 24); }
 int cp() const { return c & 0x3fffffff; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int gs() const { return n; }
 void pb(const T& t) { if (n == cp()) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pv(T t) { if (n == cp()) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pv2(const T t) { if (n == cp()) fn_00c86620(this, sizeof(T)); const int k = n; n = k + 1; d[k] = t; } T& eo() { if (n == cp()) fn_00c86620(this, sizeof(T)); return d[n++]; } void cl() { n = 0; }
 void rs(int k) { if (cp() < k) { const int z = cp() * 2; fn_00c86700(this, k < z ? z : k, sizeof(T)); } }
 void ss(int k) { rs(k); n = k; } };
template<class T, int N> struct ArI : Ar<T> { T i[N]; ArI() : Ar<T>(i, 0, 0x80000000 | N) {} ArI(int k) : Ar<T>(i, 0, 0x80000000 | N) { this->ss(k); } };
struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40"); bool ins(u32 k, u32 v) __asm__("fn_00cb92e4"); int fnd(u32 k) const __asm__("fn_00cb8954"); u32 gv(int i) const { return ((const u32*)d)[i * 2 + 1]; } bool ok(int i) const { return i <= h; } typedef struct Dm* It; bool vl(It i) const { return (int)i <= h; } It fi(u32 k) const __asm__("fn_00cb8954"); static bool ok2(const Pm* m, int i) { return i <= m->h; } bool ok3(const int& i) const { return i <= h; } bool has(const void* k) const { const void* i = (const void*)fnd((u32)k); return (int)i <= h; } int get(const void* k) const { return gv(fnd((u32)k)); } };
struct Rb;
struct Co { u32 z[5]; Rb* a; Rb* b; Rb* ga() const { return a; } Rb* gb() const { return b; } bool hs(const Rb* e) const { return e == a || e == b; } };
static inline Rb* oth(const Co* c, const Rb* e) { return (Rb*)((u32)e ^ (u32)c->a ^ (u32)c->b); }
struct Nd { int s; int pv; Co* c; int n; };
HR xg(const Ar<Co*>& all, Rb* a, Rb* b, Ar<Rb*>& oe, Ar<Co*>& oc) __asm__("xg");
HR xg(const Ar<Co*>& all, Rb* a, Rb* b, Ar<Rb*>& oe, Ar<Co*>& oc) {
 if (a == b) { { char bf[512]; Oss os(bf, 512); os << "Specify two different end bodies."; g_01558b94->ms(1, 0xabba3bb3, bf, "Constraint/Chain/hkpConstraintChainUtil.cpp", 250); } return FL; }
 Ar<Rb*> en; Pm mp;
 int me[2]; int ps[2]; for (int i = 0; i < all.gs(); i++) { Co* c = all[i];
  if (!mp.has(c->a)) { mp.ins((u32)c->a, en.gs()); en.pv(c->a); }
  if (!mp.has(c->b)) { mp.ins((u32)c->b, en.gs()); en.pv(c->b); } }
 ArI<Nd, 32> nd(en.gs());
 for (int i = 0; i < nd.gs(); i++) nd[i].s = -1;
 int ln[2]; ArI<int, 32> fr[2];
 ps[0] = -1; ps[1] = -1; const int ia = mp.get(a), ib = mp.get(b);
 nd[ia].s = 0; nd[ia].pv = -1; nd[ia].c = 0; nd[ia].n = 0;
 nd[ib].s = 1; nd[ib].pv = -1; nd[ib].c = 0; nd[ib].n = 0;
 fr[0].pb(ia); fr[1].pb(ib);

 ArI<Rb*, 32> ne; ArI<Co*, 32> nc;
 int sd = 0; HR fd = FL; Co* mc;
 for (; fd != OK; ) {
  ps[sd]++; if (ps[sd] >= fr[sd].gs()) return FL;
  const int cu = fr[sd][ps[sd]]; Rb* e = en[cu]; ne.cl(); nc.cl();
  for (int j = 0; j < all.gs(); j++) { Co* c = all[j]; if (e == c->a || e == c->b) { ne.pb((Rb*)((u32)e ^ (u32)c->a ^ (u32)c->b)); nc.pb(c); } }
  const int ot = 1 - sd;
  for (int j = 0; j < ne.gs() && (fd != OK); j++) {
   const int k = mp.get(ne[j]); Nd& q = nd[k];
   if (q.s == sd) continue;
   if (q.s == ot) {
    ln[sd] = nd[cu].n + 1; ln[ot] = q.n + 1; me[sd] = cu; me[ot] = k;
    fd = OK; mc = nc[j]; break; }
   fr[sd].pb(k); nd[k].s = sd; nd[k].pv = fr[sd][ps[sd]]; nd[k].c = nc[j]; nd[k].n = nd[cu].n + 1; }
  if (fd != OK) sd = ot; }
 { Co* c = mc; const int l0 = ln[0], l1 = ln[1]; const int to = l0 + l1;
    oe.cl(); oe.ss(to); oc.cl(); oc.ss(to);
    int it = me[0]; for (int i = l0 - 1; i > 0; i--) { oe[i] = en[it]; oc[i - 1] = nd[it].c; it = nd[it].pv; }
    oe[0] = en[it]; oc[l0 - 1] = c;
    it = me[1]; for (int i = 0; i < l1; i++) { oe[l0 + i] = en[it]; oc[l0 + i] = nd[it].c; it = nd[it].pv; }
    oc.n--; return OK; } }
// as .xg 00f41398
