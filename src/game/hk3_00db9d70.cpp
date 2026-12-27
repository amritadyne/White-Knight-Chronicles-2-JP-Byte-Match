// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db9d70 { char m_bool; hkBool_00db9d70() {} hkBool_00db9d70(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db9d70 { int m_finishing; };
struct hkThreadMemory_00db9d70 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db9d70* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db9d70 { hkBaseObject_00db9d70() { }  hkBaseObject_00db9d70(int) {} virtual ~hkBaseObject_00db9d70() ; virtual void __first_virtual(); };
struct hkReferencedObject_00db9d70 : hkBaseObject_00db9d70 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00db9d70() : m_referenceCount(1) {} hkReferencedObject_00db9d70(const hkReferencedObject_00db9d70&) { m_referenceCount = 1; }
    hkReferencedObject_00db9d70(hkFinishLoadedObjectFlag_00db9d70) {}
    virtual ~hkReferencedObject_00db9d70() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db9d70* b = static_cast<hkReferencedObject_00db9d70*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db9d70* b = static_cast<hkReferencedObject_00db9d70*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db9d70> struct hkArray_00db9d70 { T_00db9d70* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db9d70() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db9d70(hkFinishLoadedObjectFlag_00db9d70) {}
  ~hkArray_00db9d70() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db9d70), 24); }
  T_00db9d70& operator[](int i) { return m_data[i]; } const T_00db9d70& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db9d70* begin() { return m_data; }
  void pushBack(const T_00db9d70& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db9d70)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00db9d70 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct MSt_00db9d70 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00db9d70* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00db9d70 { const char* n; u32 t; u32 w; }; struct E4_00db9d70 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00db9d70* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00db9d70*)p)->n = n; ((E3_00db9d70*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00db9d70* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00db9d70* e = (E4_00db9d70*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } typedef __vector unsigned char VB; extern const VB g_01219260, g_01219250; struct Tf_00db9d70 { hkV_00db9d70 c[4]; }; static inline V4 ri(const Tf_00db9d70& t, V4 v) { V4 a = t.c[0].q, b = t.c[1].q, c = t.c[2].q; V4 h = vec_mergeh(a, c); V4 l = vec_mergel(a, c); V4 r0 = vec_mergeh(h, b); V4 r1 = vec_perm(h, b, g_01219260); V4 r2 = vec_perm(l, b, g_01219250); V4 x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); } struct Sh_00db9d70 { u32 z[4]; float m_16; u32 y[3]; hkV_00db9d70 m_32; }; struct Cd_00db9d70 { const Sh_00db9d70* m_0; u32 m_4; const Tf_00db9d70* m_8; }; struct Cp_00db9d70 { virtual void a0(); virtual void a1(); virtual void ad(const Cd_00db9d70& a, const Cd_00db9d70& b); }; struct Rs_00db9d70 { hkV_00db9d70 n; float d; }; extern "C" void fn_00ede444(const hkV_00db9d70& p, const hkV_00db9d70* v, const void* c, Rs_00db9d70& r); struct Sa_00db9d70 { u32 z[4]; u32 m_16; void gp(const Cd_00db9d70& a, const Cd_00db9d70& b, const void* in, Cp_00db9d70& c) const; };
void Sa_00db9d70::gp(const Cd_00db9d70& a, const Cd_00db9d70& b, const void* in, Cp_00db9d70& c) const { tm("TtSphereTri"); const Sh_00db9d70* sp = a.m_0; const Sh_00db9d70* tr = b.m_0; const Tf_00db9d70& ta = *a.m_8; const Tf_00db9d70& tb = *b.m_8; hkV_00db9d70 p; p.q = ri(tb, vec_sub((*a.m_8).c[3].q, tb.c[3].q)); Rs_00db9d70 r; fn_00ede444(p, &tr->m_32, &m_16, r); if (sp->m_16 + tr->m_16 > r.d) c.ad(a, b); tm("Et"); }
// as ._ZNK11Sa_00db9d702gpERK11Cd_00db9d70S2_PKvR11Cp_00db9d70 00db9d70
