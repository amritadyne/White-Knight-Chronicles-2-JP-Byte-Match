// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d976ac { char m_bool; hkBool_00d976ac() {} hkBool_00d976ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d976ac { int m_finishing; };
struct hkThreadMemory_00d976ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d976ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d976ac { hkBaseObject_00d976ac() {} virtual ~hkBaseObject_00d976ac() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d976ac : hkBaseObject_00d976ac {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d976ac() : m_referenceCount(1) {} hkReferencedObject_00d976ac(const hkReferencedObject_00d976ac&) { m_referenceCount = 1; }
    hkReferencedObject_00d976ac(hkFinishLoadedObjectFlag_00d976ac) {}
    virtual ~hkReferencedObject_00d976ac() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d976ac* b = static_cast<hkReferencedObject_00d976ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d976ac* b = static_cast<hkReferencedObject_00d976ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d976ac> struct hkArray_00d976ac { T_00d976ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d976ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d976ac(hkFinishLoadedObjectFlag_00d976ac) {}
  ~hkArray_00d976ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d976ac), 24); }
  T_00d976ac& operator[](int i) { return m_data[i]; } const T_00d976ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d976ac* begin() { return m_data; }
  void pushBack(const T_00d976ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d976ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d976ac { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00d976ac { hkV_00d976ac c[4]; }; struct Cd_00d976ac { u32 z[2]; const Tf_00d976ac* m_8; }; struct Ht_00d976ac { hkV_00d976ac n; float f; u32 k; u32 y[2]; }; struct Co_00d976ac { virtual void a(u32 c, const Ht_00d976ac& h); }; struct NC_00d976ac { u32 z[2]; Co_00d976ac* m_8; void h(u32 c_, const Ht_00d976ac& h); }; static inline void rot(hkV_00d976ac& o, const Tf_00d976ac& r, const hkV_00d976ac& v) { const V4 z = {0,0,0,0}; const V4& n = v.q; V4 a = vec_madd(vec_splat(n, 0), r.c[0].q, z); a = vec_madd(vec_splat(n, 1), r.c[1].q, a); o.q = vec_madd(vec_splat(n, 2), r.c[2].q, a); }
void NC_00d976ac::h(u32 c_, const Ht_00d976ac& h) { const Cd_00d976ac& c = *(const Cd_00d976ac*)c_; Ht_00d976ac t = h; rot(t.n, *c.m_8, h.n); m_8->a(c_, t); }
// as ._ZN11NC_00d976ac1hEjRK11Ht_00d976ac 00d976ac
