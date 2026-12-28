from hv1 import *; from cds import *
t=H()+'''
#undef TM
struct TN { void* al(int n, int cls) __asm__("fn_00c8f588"); void fst(const void* p) __asm__("fn_00c90708"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TN* TT __asm__("hkThreadMemory__s_threadMemoryInstance");
#define TM TT
struct Ca { const void* a; const void* b; Ca(const void* p, const void* c) __asm__("fn_00cd88c0"); };
struct It { const char* n; int v; };
struct It8 { int v; const char* n; }; struct En { const char* nm; It8* d; int n; int x3, x4; };
struct Mb { const char* nm; const void* c; const En* e; int p[3]; };
template <class T> struct Sa { T* d; int n; };
struct Hd { u32 a, b; Hd(const Ca& c, const char* n) __asm__("fn_00cd8a30"); const Sa<u8>& ar(int i) const __asm__("fn_00cd8868"); void** p(int i) const __asm__("fn_00cd86e8"); const char** s(int i) const __asm__("fn_00cd86fc"); };
struct Pm { void* d; int n; int h; int fnd(const void* k) const __asm__("fn_00cb8954"); int get(const void* k, unsigned long d) const __asm__("fn_00cb88d8"); void ins(const void* k, unsigned long v) __asm__("fn_00cb92e4"); ~Pm() __asm__("fn_00cb8e40"); bool has(const void* k) const { return fnd(k) <= h; } };
struct El { void* p; Pm m; }; extern const char g_cls[] __asm__("lbl_01557468");
struct W { Ar<El> m_0; ~W(); };
static inline void fe(const En& e) { for (int i = 0; i < e.n; i++) TM->fst(e.d[i].n); TM->fst(e.d); TM->fst(e.nm); }
static inline void fr(El& e) { void* const p = e.p; Ca c(p, g_cls);
  { Hd h(c, "declaredEnums"); const Sa<En>& a = (const Sa<En>&)h.ar(0); const int n = a.n; const En* d = a.d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }
  { Hd h(c, "declaredMembers"); const Sa<Mb>& a = (const Sa<Mb>&)h.ar(0); const int n = a.n; const Mb* d = a.d; for (int i = 0; i < n; i++) { const Mb& m = d[i]; const En* q = m.e; if (q && e.m.has(q) && e.m.get(q, 0)) { fe(*q); TM->fst(q); e.m.ins(q, 0); } TM->fst(m.nm); } TM->fst(d); }
  { Hd h(c, "defaults"); TM->fst(*h.p(0)); } { Hd h(c, "name"); TM->fst(*h.s(0)); } TM->fst(p); }
W::~W() { for (int i = 0; i < m_0.n; i++) { fr(m_0[i]); m_0[i].m.~Pm(); } }
// as ._ZN1WD1Ev 00d191a0
'''
if __name__=='__main__': go('00d191a0',t,w=190,m=60)
