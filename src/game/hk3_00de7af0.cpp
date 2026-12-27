// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <ppu_intrinsics.h>
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de7af0 { char m_bool; hkBool_00de7af0() {} hkBool_00de7af0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de7af0 { int m_finishing; };
struct hkThreadMemory_00de7af0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de7af0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de7af0 { hkBaseObject_00de7af0() { }  hkBaseObject_00de7af0(int) {} virtual ~hkBaseObject_00de7af0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de7af0 : hkBaseObject_00de7af0 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00de7af0() { m_referenceCount = 1; } 
    hkReferencedObject_00de7af0(hkFinishLoadedObjectFlag_00de7af0) {}
    virtual ~hkReferencedObject_00de7af0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de7af0* b = static_cast<hkReferencedObject_00de7af0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de7af0* b = static_cast<hkReferencedObject_00de7af0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de7af0> struct hkArray_00de7af0 { T_00de7af0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de7af0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de7af0(hkFinishLoadedObjectFlag_00de7af0) {}
  ~hkArray_00de7af0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de7af0), 24); }
  T_00de7af0& operator[](int i) { return m_data[i]; } const T_00de7af0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de7af0* begin() { return m_data; }
  void pushBack(const T_00de7af0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de7af0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkVector4_00de7af0 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
struct Coll_00de7af0; struct Shp_00de7af0 { u32 z[3]; int m_type; }; struct CB_00de7af0 { const Shp_00de7af0* m_s; u32 k; const void* m_m; const CB_00de7af0* m_p; const Coll_00de7af0* root() const { const CB_00de7af0* p = this; while (p->m_p) p = p->m_p; return (const Coll_00de7af0*)p; }  };
struct Coll_00de7af0 : CB_00de7af0 { char z[60]; float m_ap; }; struct Tm_00de7af0 { hkVector4_00de7af0 z[4]; void setMulInverseMul(const void* a, const void* b) __asm__("fn_00c89c3c"); }; struct CM_00de7af0;
struct Ca_00de7af0 { u8 z[12]; void init(const Shp_00de7af0* a, const Shp_00de7af0* b, const Tm_00de7af0& t) __asm__("fn_00eaff00"); void init2(const Shp_00de7af0* a, const Shp_00de7af0* b, const Tm_00de7af0& t) __asm__("fn_00eb021c"); };
struct CoA_00de7af0 : hkReferencedObject_00de7af0 { CM_00de7af0* m_cm; CoA_00de7af0(CM_00de7af0* c) : m_cm(c) {} virtual void a0(); }; struct ILC_00de7af0 : CoA_00de7af0 { ILC_00de7af0(CM_00de7af0* c) : CoA_00de7af0(c) {} virtual void a1(); };
struct GA_00de7af0 : ILC_00de7af0 { Ca_00de7af0 m_c; float m_24, m_28; hkVector4_00de7af0 m_n __attribute__((aligned(16))); GA_00de7af0(const CB_00de7af0& a, const CB_00de7af0& b, CM_00de7af0* c); virtual void a2(); };
static inline float mn(float a, float b) { return __fsel(a - b, b, a); }
GA_00de7af0::GA_00de7af0(const CB_00de7af0& a, const CB_00de7af0& b, CM_00de7af0* c) : ILC_00de7af0(c) { const Shp_00de7af0* sa = a.m_s; const Shp_00de7af0* sb = b.m_s; Tm_00de7af0 t; t.setMulInverseMul(a.m_m, b.m_m); if (sb->m_type != 3) m_c.init(sa, sb, t); else m_c.init2(sa, sb, t); m_n.zero(); m_n(3) = -1.0f; m_24 = -1.0f; m_28 = mn(a.root()->m_ap, b.root()->m_ap); }
// as ._ZN11GA_00de7af0C1ERK11CB_00de7af0S2_P11CM_00de7af0 00de7af0
// as ._ZN11GA_00de7af0C2ERK11CB_00de7af0S2_P11CM_00de7af0 00de7df8
