// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5af98 { char m_bool; hkBool_00f5af98() {} hkBool_00f5af98(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5af98 { int m_finishing; };
struct hkThreadMemory_00f5af98 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5af98* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5af98 { hkBaseObject_00f5af98() {} virtual ~hkBaseObject_00f5af98() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5af98 : hkBaseObject_00f5af98 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f5af98() : m_referenceCount(1) {} hkReferencedObject_00f5af98(const hkReferencedObject_00f5af98&) { m_referenceCount = 1; }
    hkReferencedObject_00f5af98(hkFinishLoadedObjectFlag_00f5af98) {}
    virtual ~hkReferencedObject_00f5af98() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5af98* b = static_cast<hkReferencedObject_00f5af98*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5af98* b = static_cast<hkReferencedObject_00f5af98*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5af98> struct hkArray_00f5af98 { T_00f5af98* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5af98() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5af98(hkFinishLoadedObjectFlag_00f5af98) {}
  ~hkArray_00f5af98() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5af98), 24); }
  T_00f5af98& operator[](int i) { return m_data[i]; } const T_00f5af98& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5af98* begin() { return m_data; }
  void pushBack(const T_00f5af98& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5af98)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f5af98 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Aa_00f5af98 { hkV_00f5af98 a, b; }; struct Wh_00f5af98 { hkV_00f5af98 z[5]; hkV_00f5af98 m_80, m_96; hkV_00f5af98 y[7]; }; struct Di_00f5af98 { u8 z[32]; signed char m_32; }; struct Vd_00f5af98 { u32 z[7]; const Di_00f5af98* m_28; u32 y[10]; hkArray_00f5af98<Wh_00f5af98> m_72; }; struct VR_00f5af98 { void a(const Vd_00f5af98& v, Aa_00f5af98& o); };
void VR_00f5af98::a(const Vd_00f5af98& v, Aa_00f5af98& o) { const hkArray_00f5af98<Wh_00f5af98>& a = v.m_72; hkV_00f5af98& mx = o.b; hkV_00f5af98& mn = o.a; o.a.q = vec_min(a[0].m_80.q, a[0].m_96.q); mx.q = vec_max(a[0].m_80.q, a[0].m_96.q); for (int i = 1; i < v.m_28->m_32; i++) { const hkV_00f5af98& x = a[i].m_80; const hkV_00f5af98& y = a[i].m_96; o.a.q = vec_min(o.a.q, y.q); o.a.q = vec_min(o.a.q, x.q); mx.q = vec_max(mx.q, y.q); mx.q = vec_max(mx.q, x.q); } }
// as ._ZN11VR_00f5af981aERK11Vd_00f5af98R11Aa_00f5af98 00f5af98
