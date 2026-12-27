// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f48864 { char m_bool; hkBool_00f48864() {} hkBool_00f48864(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f48864 { int m_finishing; };
struct hkThreadMemory_00f48864 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f48864* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f48864 {  virtual ~hkBaseObject_00f48864() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f48864 : hkBaseObject_00f48864 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f48864() { m_referenceCount = 1; } 
    hkReferencedObject_00f48864(hkFinishLoadedObjectFlag_00f48864) {}
    virtual ~hkReferencedObject_00f48864() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f48864* b = static_cast<hkReferencedObject_00f48864*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f48864* b = static_cast<hkReferencedObject_00f48864*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f48864> struct hkArray_00f48864 { T_00f48864* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f48864() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f48864(hkFinishLoadedObjectFlag_00f48864) {}
  ~hkArray_00f48864() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f48864), 24); }
  T_00f48864& operator[](int i) { return m_data[i]; } const T_00f48864& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f48864* begin() { return m_data; }
  void pushBack(const T_00f48864& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f48864)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f48864 { V4 q; }; static inline V4 z4() { V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 mk3(float a, float b, float c) { union { V4 q; float r[4]; } u; u.r[0] = a; u.r[1] = b; u.r[2] = c; u.r[3] = 0.0f; return u.q; } struct Mo_00f48864 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void a17(); virtual void a18(); virtual void a19(); virtual void a20(); virtual void pi(const hkV_00f48864& f, const hkV_00f48864& p); }; struct Rb_00f48864 { u32 z[56]; Mo_00f48864 m_224; }; extern "C" { void fn_010571e4(void*); float fn_010571a4(const Mo_00f48864*); } struct Wh_00f48864 { hkV_00f48864 m_0, m_16; u32 z; Rb_00f48864* m_36; u32 y[10]; hkV_00f48864 m_80; hkV_00f48864 x[8]; }; struct Pw_00f48864 { float z[7]; float m_28, m_32, y; }; struct Dt_00f48864 { u32 z[35]; Pw_00f48864* m_140; }; struct Va_00f48864 { u32 z[6]; Rb_00f48864* m_24; Dt_00f48864* m_28; u32 y[10]; Wh_00f48864* m_72; void af(float t, int i, float p); };
void Va_00f48864::af(float t, int i, float p) { Wh_00f48864& w = m_72[i]; hkV_00f48864 v; const float k = t * p; const V4 s0 = spl(k); v.q = vec_madd(w.m_16.q, s0, z4()); if (p > 0.0f) { Rb_00f48864* c = m_24; fn_010571e4(c); ((Mo_00f48864*)((char*)c + 224))->pi(v, w.m_80); } Rb_00f48864* g = w.m_36; Mo_00f48864* m = (Mo_00f48864*)((char*)g + 224); if (g) { v.q = vec_madd(v.q, spl(-m_28->m_140[i].m_28), z4()); const float mx = t * (fn_010571a4(m) * m_28->m_140[i].m_32); const float l2 = x0(dt3(v.q, v.q)); if (mx * mx < l2) { v.q = vec_madd(v.q, spl(mx * (1.0f / __fsqrts(l2))), z4()); } m->pi(v, w.m_80); } }
// as ._ZN11Va_00f488642afEfif 00f48864
