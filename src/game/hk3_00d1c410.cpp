#include "wkc2.h"
extern "C" void stub_lcp_00d1c8f0(const char** p) { p[0] = "pad0"; p[1] = "pad1"; p[2] = "pad2"; p[3] = "pad3"; p[4] = "pad4"; p[5] = "pad5"; p[6] = "pad6"; p[7] = "pad7"; p[8] = "pad8"; p[9] = "pad9"; p[10] = "pad10"; p[11] = "pad11"; p[12] = "pad12"; p[13] = "pad13"; p[14] = "pad14"; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

#undef TM
struct TN { void* al(int n, int cls) __asm__("fn_00c8f588"); void fst(const void* p) __asm__("fn_00c90708"); void fr1(const void* const& p) { fst(p); } int fr2(const void* p) { fst(p); return 0; }  void fr3(const char* p) { fst(p); } void fr4(unsigned long p) { fst((const void*)p); } void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TN* TT __asm__("hkThreadMemory__s_threadMemoryInstance");
#define TM TT
struct Ca { const void* a; const void* b; Ca(const void* p, const void* c) __asm__("fn_00cd88c0"); };
struct It { const char* n; int v; };
struct It8 { int v; const char* n; }; struct En { const char* nm; It8* d; int n; int x3, x4; };
struct Mb { const char* nm; const void* c; const En* e; int p[3]; };
template <class T> struct Sa { T* d; int n; };
struct Hd { u32 a, b; Hd(const Ca& c, const char* n) __asm__("fn_00cd8a30"); const Sa<u8>& ar(int i) const __asm__("fn_00cd8868"); void** p(int i) const __asm__("fn_00cd86e8"); const char** s(int i) const __asm__("fn_00cd86fc"); };
struct Pq { void* d; int n; int h; bool ok3(long i) const { return (int)i <= h; } }; struct Pm { void* d; int n; int h; int fnd_(unsigned long k) const __asm__("fn_00cb8954"); int fnd(const void* k) const { return fnd_((unsigned long)k); } int get_(unsigned long k, unsigned long d) const __asm__("fn_00cb88d8"); int get(const void* k, unsigned long d) const { return get_((unsigned long)k, d); } int ins_(unsigned long k, unsigned long v) __asm__("fn_00cb92e4"); void ins(const void* const& k, unsigned long v) { ins_((unsigned long)k, v); } ~Pm() __asm__("fn_00cb8e40"); bool has(const void* k) const { const void* i = (const void*)fnd(k); return (int)i <= h; } };
struct El { void* p; Pm m; }; struct hkClass; extern const hkClass g_cls __asm__("lbl_01557468");
static inline __attribute__((always_inline)) void fe(const En& e) { const It8* const d = e.d; for (int i = 0; i < e.n; i++) TM->fr1(d[i].n); TM->fr1(d); TM->fst(e.nm); }
static inline __attribute__((always_inline)) void TM_(const En* q) { fe(*q); }
static inline __attribute__((always_inline)) void fa_(const Sa<En>& a) { const int n = a.n; const En* d = a.d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }
static inline __attribute__((always_inline)) void fb_(const En* d, int n) { for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }
static inline __attribute__((always_inline)) void fq(const En* q) { fe(*q); }
static inline __attribute__((always_inline)) void fp(const En* q) { fe(*q); TM->fst(q); }
static inline __attribute__((always_inline)) void fr_(void* p, Pm& m_) { Ca c(p, &g_cls); { const Sa<En>& a = (const Sa<En>&)Hd(c, "declaredEnums").ar(0); const int n = a.n; const En* d = a.d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); } { const Sa<Mb>& a = (const Sa<Mb>&)Hd(c, "declaredMembers").ar(0); Pm& em = m_; const int n = a.n; const Mb* d = a.d; for (int i = 0; i < n; i++) { const Mb& m = d[i]; const En* q = m.e; if (q) if (em.has(q)) if (em.get(q, 0)) { fe(*q); TM->fst(q); em.ins(q, 0); } TM->fst(m.nm); } TM->fst(d); } { void* const z = *Hd(c, "defaults").p(0); TM->fst(z); } { const char* const z = *Hd(c, "name").s(0); TM->fst(z); } TM->fst(p); }
static inline __attribute__((always_inline)) void fr(El& e) { fr_(e.p, e.m); }
static inline __attribute__((always_inline)) void lp_(Ar<El>& a) { for (int i = 0; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); } }
struct W { Ar<El> m_0; __attribute__((always_inline)) ~W() { lp_(m_0); } };
struct Sm { u32 p[4]; ~Sm() __asm__("fn_01056ae4"); }; struct S3 { u32 p[3]; ~S3() __asm__("fn_01056ae4"); };
struct RB { virtual ~RB() __asm__("fn_00ceedb0"); u32 p[7]; };
struct stub_C0 { virtual ~stub_C0(); }; stub_C0::~stub_C0() {}
struct stub_C1 { virtual ~stub_C1(); }; stub_C1::~stub_C1() {}
struct stub_C2 { virtual ~stub_C2(); }; stub_C2::~stub_C2() {}
struct stub_C3 { virtual ~stub_C3(); }; stub_C3::~stub_C3() {}
struct stub_C4 { virtual ~stub_C4(); }; stub_C4::~stub_C4() {}
struct stub_C5 { virtual ~stub_C5(); }; stub_C5::~stub_C5() {}
struct stub_C6 { virtual ~stub_C6(); }; stub_C6::~stub_C6() {}
struct stub_C7 { virtual ~stub_C7(); }; stub_C7::~stub_C7() {}
struct stub_C8 { virtual ~stub_C8(); }; stub_C8::~stub_C8() {}
struct stub_C9 { virtual ~stub_C9(); }; stub_C9::~stub_C9() {}
struct stub_C10 { virtual ~stub_C10(); }; stub_C10::~stub_C10() {}
struct stub_C11 { virtual ~stub_C11(); }; stub_C11::~stub_C11() {}
struct stub_C12 { virtual ~stub_C12(); }; stub_C12::~stub_C12() {}
struct stub_C13 { virtual ~stub_C13(); }; stub_C13::~stub_C13() {}
struct stub_C14 { virtual ~stub_C14(); }; stub_C14::~stub_C14() {}
struct stub_C15 { virtual ~stub_C15(); }; stub_C15::~stub_C15() {}
struct stub_C16 { virtual ~stub_C16(); }; stub_C16::~stub_C16() {}
struct stub_C17 { virtual ~stub_C17(); }; stub_C17::~stub_C17() {}
struct stub_C18 { virtual ~stub_C18(); }; stub_C18::~stub_C18() {}
struct stub_C19 { virtual ~stub_C19(); }; stub_C19::~stub_C19() {}
struct stub_C20 { virtual ~stub_C20(); }; stub_C20::~stub_C20() {}
struct stub_C21 { virtual ~stub_C21(); }; stub_C21::~stub_C21() {}
struct stub_C22 { virtual ~stub_C22(); }; stub_C22::~stub_C22() {}
struct stub_C23 { virtual ~stub_C23(); }; stub_C23::~stub_C23() {}
struct stub_C24 { virtual ~stub_C24(); }; stub_C24::~stub_C24() {}
struct stub_C25 { virtual ~stub_C25(); }; stub_C25::~stub_C25() {}
struct stub_C26 { virtual ~stub_C26(); }; stub_C26::~stub_C26() {}
struct stub_C27 { virtual ~stub_C27(); }; stub_C27::~stub_C27() {}
struct stub_C28 { virtual ~stub_C28(); }; stub_C28::~stub_C28() {}
struct stub_C29 { virtual ~stub_C29(); }; stub_C29::~stub_C29() {}
struct stub_C30 { virtual ~stub_C30(); }; stub_C30::~stub_C30() {}
struct stub_C31 { virtual ~stub_C31(); }; stub_C31::~stub_C31() {}
struct stub_C32 { virtual ~stub_C32(); }; stub_C32::~stub_C32() {}
struct stub_C33 { virtual ~stub_C33(); }; stub_C33::~stub_C33() {}
struct stub_C34 { virtual ~stub_C34(); }; stub_C34::~stub_C34() {}
struct stub_C35 { virtual ~stub_C35(); }; stub_C35::~stub_C35() {}
struct stub_C36 { virtual ~stub_C36(); }; stub_C36::~stub_C36() {}
struct stub_C37 { virtual ~stub_C37(); }; stub_C37::~stub_C37() {}
struct stub_C38 { virtual ~stub_C38(); }; stub_C38::~stub_C38() {}
struct stub_C39 { virtual ~stub_C39(); }; stub_C39::~stub_C39() {}
struct stub_C40 { virtual ~stub_C40(); }; stub_C40::~stub_C40() {}
struct stub_C41 { virtual ~stub_C41(); }; stub_C41::~stub_C41() {}
struct stub_C42 { virtual ~stub_C42(); }; stub_C42::~stub_C42() {}
struct stub_R : RB { W m_32; Sm m_44; S3 m_60; virtual ~stub_R(); };
stub_R::~stub_R() { }



// as ._ZN6stub_RD2Ev 00d1c410
