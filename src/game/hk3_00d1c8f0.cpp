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
struct stub_R : RB { W m_32; Sm m_44; S3 m_60; virtual ~stub_R(); };
stub_R::~stub_R() { }

// as ._ZN6stub_RD1Ev 00d1c8f0
