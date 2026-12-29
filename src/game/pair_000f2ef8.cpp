#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }
    int release() { return --*(volatile int*)&n; }
    void addref() { rf_inc(&n); rf_get(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    Rf() { p = 0; }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }
    bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { int n; void add() { ref_inc(&n); ref_get(&n); } int dec() { return --*(volatile int*)&n; } };
struct OV { virtual void v0(); virtual void del(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);

template<class A, class B> struct pr { A first; B second; pr() {} pr(const A& a, const B& b) : first(a), second(b) {} template<class C, class D> pr(const pr<C, D>& o) : first(o.first), second(o.second) {} };
template<class A, class B> inline pr<A, B> mp(A a, B b) { return pr<A, B>(a, b); }
template<class T> struct ls { bool operator()(const T& a, const T& b) const { return a < b; } };
template<class K, class V> struct Tree { typedef pr<const K, V> VT;
  struct Nd; typedef Nd* NP; struct Nd { NP l, p, r; VT v; char c, nil; };
  static NP& L(NP n) { return n->l; } static NP& Pa(NP n) { return n->p; } static NP& Ri(NP n) { return n->r; } static char& nl(NP n) { return (char&)n->nil; } static const K& Ke(NP n) { return n->v.first; }
  static NP mx(NP p) { while (!nl(Ri(p))) p = Ri(p); return p; }
  struct It { NP p; It() {} It(NP n) : p(n) {} bool operator==(const It& o) const { return p == o.p; }
    It& operator--() { dec(); return *this; }
    void dec() { if (nl(p)) p = Ri(p); else if (!nl(L(p))) p = mx(L(p)); else { NP q; while (!nl(q = Pa(p)) && p == L(q)) p = q; if (!nl(q)) p = q; } } };
  ls<K> cmp; NP h; u32 n;
  NP Rt() { return Pa(h); } It begin() { return It(L(h)); }
  It ins(bool a, NP w, const VT& v) __asm__("fn_00be68a8");
  pr<It, bool> insert(const VT& v) { NP t = Rt(), w = h; bool a = true;
    while (!nl(t)) { w = t; a = cmp(v.first, Ke(t)); t = a ? L(t) : Ri(t); }
    It i = It(w); if (!a) ; else if (i == begin()) return pr<It, bool>(ins(true, w, v), true); else --i;
    if (cmp(Ke(i.p), v.first)) return pr<It, bool>(ins(a, w, v), true); else return pr<It, bool>(i, false); } };
struct MM { char p[8]; Tree<u32, R12> t; };
extern "C" void fn_000f2ef8(MM* m, u32 k, const R12& v) { m->t.insert(mp(k, v)); }
