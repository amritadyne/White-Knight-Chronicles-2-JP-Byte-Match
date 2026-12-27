// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } typedef __vector unsigned char VB; extern const VB g_012192b0, g_012192a0; struct Tf { hkV c[4]; }; static inline V4 ri(const Tf& t, V4 v) { V4 a = t.c[0].q, b = t.c[1].q, c = t.c[2].q; V4 h = vec_mergeh(a, c); V4 l = vec_mergel(a, c); V4 r0 = vec_mergeh(h, b); V4 r1 = vec_perm(h, b, g_012192b0); V4 r2 = vec_perm(l, b, g_012192a0); V4 x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); } struct Sh { u32 z[4]; float m_16; u32 y[3]; hkV m_32; }; struct Cd { const Sh* m_0; u32 m_4; const Tf* m_8; }; struct Cp { virtual void a0(); virtual void a1(); virtual void ad(const Cd& a, const Cd& b); }; struct Rs { hkV n; float d; }; extern "C" void fn_00ede444(const hkV& p, const hkV* v, const void* c, Rs& r); struct Sa { u32 z[4]; u32 m_16; }; struct B0 { u8 e; B0() { e = 0; } virtual void a0(); virtual void a1(); virtual void ad(const Cd& a, const Cd& b); ~B0() {  } }; struct Fl : B0 { Cp* m_8; Fl(Cp* c) : m_8(c) {} virtual void ad(const Cd& a, const Cd& b); };static inline void rio(hkV& o, const Tf& t, V4 v) { o.q = ri(t, v); } static inline void stt(const hkV& p, const Sh* tr, const void* k, Rs& r) { fn_00ede444(p, &tr->m_32, k, r); } struct Tc { u32 x[3]; }; extern "C" void fn_00ede078(const hkV* v, Tc& c); static inline void gp(const Cd& a, const Cd& b, const void* in, B0& c) { tm("TtSphereTri"); const Sh* sp = a.m_0; const Sh* tr = b.m_0; Tc k; fn_00ede078(&tr->m_32, k); const Tf& tb = *b.m_8; hkV p; p.q = ri(tb, vec_sub((*a.m_8).c[3].q, tb.c[3].q)); Rs r; fn_00ede444(p, &tr->m_32, &k, r); if (sp->m_16 + tr->m_16 > r.d) c.ad(a, b); tm("Et"); }
void f(const Cd& a, const Cd& b, const void* in, Cp* c_) { Fl c(c_); gp(b, a, in, c); }
// as ._Z1fRK2CdS1_PKvP2Cp 00dbb4cc
