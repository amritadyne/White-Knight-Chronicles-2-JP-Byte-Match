// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbbdf0 { char m_bool; hkBool_00dbbdf0() {} hkBool_00dbbdf0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbbdf0 { int m_finishing; };
struct hkThreadMemory_00dbbdf0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbbdf0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbbdf0 {  virtual ~hkBaseObject_00dbbdf0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbbdf0 : hkBaseObject_00dbbdf0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dbbdf0() : m_referenceCount(1) {} hkReferencedObject_00dbbdf0(const hkReferencedObject_00dbbdf0&) { m_referenceCount = 1; }
    hkReferencedObject_00dbbdf0(hkFinishLoadedObjectFlag_00dbbdf0) {}
    virtual ~hkReferencedObject_00dbbdf0() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbbdf0* b = static_cast<hkReferencedObject_00dbbdf0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbbdf0* b = static_cast<hkReferencedObject_00dbbdf0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbbdf0> struct hkArray_00dbbdf0 { T_00dbbdf0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbbdf0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbbdf0(hkFinishLoadedObjectFlag_00dbbdf0) {}
  ~hkArray_00dbbdf0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbbdf0), 24); }
  T_00dbbdf0& operator[](int i) { return m_data[i]; } const T_00dbbdf0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbbdf0* begin() { return m_data; }
  void pushBack(const T_00dbbdf0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbbdf0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dbbdf0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct MSt_00dbbdf0 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dbbdf0* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dbbdf0 { const char* n; u32 t; u32 w; }; struct E4_00dbbdf0 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dbbdf0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00dbbdf0*)p)->n = n; ((E3_00dbbdf0*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00dbbdf0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dbbdf0* e = (E4_00dbbdf0*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } typedef __vector unsigned char VB; extern const VB g_012192d0, g_012192c0; struct Tf_00dbbdf0 { hkV_00dbbdf0 c[4]; }; static inline V4 ri(const Tf_00dbbdf0& t, V4 v) { V4 a = t.c[0].q, b = t.c[1].q, c = t.c[2].q; V4 h = vec_mergeh(a, c); V4 l = vec_mergel(a, c); V4 r0 = vec_mergeh(h, b); V4 r1 = vec_perm(h, b, g_012192d0); V4 r2 = vec_perm(l, b, g_012192c0); V4 x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); } struct Sh_00dbbdf0 { u32 z[4]; float m_16; u32 y[3]; hkV_00dbbdf0 m_32; }; struct Cd_00dbbdf0 { const Sh_00dbbdf0* m_0; u32 m_4; const Tf_00dbbdf0* m_8; }; struct Cp_00dbbdf0 { virtual void a0(); virtual void a1(); virtual void ad(const Cd_00dbbdf0& a, const Cd_00dbbdf0& b); }; struct Rs_00dbbdf0 { hkV_00dbbdf0 n; float d; }; extern "C" int fn_00ede444(const hkV_00dbbdf0& p, const hkV_00dbbdf0* v, const void* c, Rs_00dbbdf0& r); struct Sa_00dbbdf0 { u32 z[4]; u32 m_16; }; struct B0_00dbbdf0 { u8 e; B0_00dbbdf0() { e = 0; } virtual void a0(); virtual void a1(); virtual void ad(const Cd_00dbbdf0& a, const Cd_00dbbdf0& b); ~B0_00dbbdf0() {  } }; struct Fl_00dbbdf0 : B0_00dbbdf0 { Cp_00dbbdf0* m_8; Fl_00dbbdf0(Cp_00dbbdf0* c) : m_8(c) {} virtual void ad(const Cd_00dbbdf0& a, const Cd_00dbbdf0& b); };static inline void rio(hkV_00dbbdf0& o, const Tf_00dbbdf0& t, V4 v) { o.q = ri(t, v); } static inline void stt(const hkV_00dbbdf0& p, const Sh_00dbbdf0* tr, const void* k, Rs_00dbbdf0& r) { fn_00ede444(p, &tr->m_32, k, r); } static inline void gp(const Sa_00dbbdf0& s, const Cd_00dbbdf0& a, const Cd_00dbbdf0& b, const void* in, B0_00dbbdf0& c) { tm("TtSphereTri"); const Sh_00dbbdf0* sp = a.m_0; const Sh_00dbbdf0* tr = b.m_0; const Tf_00dbbdf0& ta = *a.m_8; const Tf_00dbbdf0& tb = *b.m_8; hkV_00dbbdf0 p; p.q = ri(tb, vec_sub((*a.m_8).c[3].q, tb.c[3].q)); Rs_00dbbdf0 r; fn_00ede444(p, &tr->m_32, &s.m_16, r); if (sp->m_16 + tr->m_16 > r.d) c.ad(a, b); tm("Et"); }
void f_00dbbdf0(const Sa_00dbbdf0& s, const Cd_00dbbdf0& a, const Cd_00dbbdf0& b, const void* in, void* c_) { Fl_00dbbdf0 c((Cp_00dbbdf0*)c_); gp(s, b, a, in, c); }
// as ._Z10f_00dbbdf0RK11Sa_00dbbdf0RK11Cd_00dbbdf0S4_PKvPv 00dbbdf0
