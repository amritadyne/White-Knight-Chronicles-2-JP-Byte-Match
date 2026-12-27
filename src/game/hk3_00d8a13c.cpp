// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8a13c { char m_bool; hkBool_00d8a13c() {} hkBool_00d8a13c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8a13c { int m_finishing; };
struct hkThreadMemory_00d8a13c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8a13c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8a13c { hkBaseObject_00d8a13c() {} virtual ~hkBaseObject_00d8a13c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d8a13c : hkBaseObject_00d8a13c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d8a13c() { m_referenceCount = 1; } hkReferencedObject_00d8a13c(const hkReferencedObject_00d8a13c&) { m_referenceCount = 1; }
    hkReferencedObject_00d8a13c(hkFinishLoadedObjectFlag_00d8a13c) {}
    virtual ~hkReferencedObject_00d8a13c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8a13c* b = static_cast<hkReferencedObject_00d8a13c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8a13c* b = static_cast<hkReferencedObject_00d8a13c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8a13c> struct hkArray_00d8a13c { T_00d8a13c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8a13c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8a13c(hkFinishLoadedObjectFlag_00d8a13c) {}
  ~hkArray_00d8a13c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8a13c), 24); }
  T_00d8a13c& operator[](int i) { return m_data[i]; } const T_00d8a13c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8a13c* begin() { return m_data; }
  void pushBack(const T_00d8a13c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8a13c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8a13c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
struct Aa_00d8a13c { hkV_00d8a13c a, b; }; struct Tf_00d8a13c { V4 q[4]; }; extern const Tf_00d8a13c g_015571c0; struct Sh_00d8a13c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(const Tf_00d8a13c& t, float r, Aa_00d8a13c& o) const; void gx(const Tf_00d8a13c& t, float r, Aa_00d8a13c& o) const { x(t, r, o); } }; struct CS_00d8a13c : Sh_00d8a13c { void c(hkV_00d8a13c& o) const; };
void CS_00d8a13c::c(hkV_00d8a13c& o) const { Aa_00d8a13c t; const Sh_00d8a13c& s = *this; s.x(g_015571c0, 0.0f, t); const V4 z = {0,0,0,0}; o.q = vec_add(t.b.q, t.a.q); o.q = vec_madd(o.q, spl(0.5f), z); }
// as ._ZNK11CS_00d8a13c1cER12hkV_00d8a13c 00d8a13c
