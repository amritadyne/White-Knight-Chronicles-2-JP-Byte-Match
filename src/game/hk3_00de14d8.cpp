// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de14d8 { char m_bool; hkBool_00de14d8() {} hkBool_00de14d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de14d8 { int m_finishing; };
struct hkThreadMemory_00de14d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de14d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de14d8 {  virtual ~hkBaseObject_00de14d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de14d8 : hkBaseObject_00de14d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de14d8() { m_referenceCount = 1; } 
    hkReferencedObject_00de14d8(hkFinishLoadedObjectFlag_00de14d8) {}
    virtual ~hkReferencedObject_00de14d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de14d8* b = static_cast<hkReferencedObject_00de14d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de14d8* b = static_cast<hkReferencedObject_00de14d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de14d8> struct hkArray_00de14d8 { T_00de14d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de14d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de14d8(hkFinishLoadedObjectFlag_00de14d8) {}
  ~hkArray_00de14d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de14d8), 24); }
  T_00de14d8& operator[](int i) { return m_data[i]; } const T_00de14d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de14d8* begin() { return m_data; }
  void pushBack(const T_00de14d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de14d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de14d8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct MSt_00de14d8 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00de14d8* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00de14d8 { const char* n; u32 t; u32 w; }; struct E4_00de14d8 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00de14d8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00de14d8*)p)->n = n; ((E3_00de14d8*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00de14d8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00de14d8* e = (E4_00de14d8*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } extern const V4 g_01219e20, g_01219e30, g_0120e530[16]; struct In_00de14d8 { hkV_00de14d8 a, b; u32 z[2]; float m_40; float m_44; };  struct Out_00de14d8 { hkV_00de14d8 n; float fr; int ei; u32 y[2]; int k[8]; int ix; }; struct Ps_00de14d8 { u32 z[4]; hkV_00de14d8 pl, ce, hf; hkBool_00de14d8 cr(const In_00de14d8& i, Out_00de14d8& o) const; };
static inline float dp(hkV_00de14d8 p, const hkV_00de14d8& a) { return x0(vec_add(dt3(p.q, a.q), vec_splat(p.q, 3))); }
hkBool_00de14d8 Ps_00de14d8::cr(const In_00de14d8& i, Out_00de14d8& o) const { tm("TtrcPlane"); const hkV_00de14d8& pr = pl; const hkV_00de14d8& ia = i.a; const hkV_00de14d8& ib = i.b; const V4 pc = pr.q; hkBool_00de14d8 r; const float d0 = dp(pr, ia); const float d1 = dp(pr, ib); if (d0 >= 0.0f && d1 < 0.0f) { const float f = d0 / (d0 - d1); V4 t = spl(f); V4 h = vec_madd(t, ib.q, vec_madd(vec_sub(g_01219e20, t), ia.q, z4())); V4 d = vec_andc(vec_sub(h, ce.q), g_01219e30); if (vec_all_eq((__vector unsigned int)vec_or(g_0120e530[14], (V4)vec_cmpge(hf.q, d)), (__vector unsigned int)vec_splat_s32(-1))) { o.fr = f; o.n = pr; o.k[o.ix] = -1; r = true; goto en; } } r = false; en: tm("Et"); return r; }
// as ._ZNK11Ps_00de14d82crERK11In_00de14d8R12Out_00de14d8 00de14d8
