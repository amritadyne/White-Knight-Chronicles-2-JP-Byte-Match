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
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
struct hkVector4 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
struct Coll; struct Shp { u32 z[3]; int m_type; }; struct CB { const Shp* m_s; u32 k; const void* m_m; const CB* m_p; const Coll* root() const { const CB* p = this; while (p->m_p) p = p->m_p; return (const Coll*)p; }  };
struct Coll : CB { char z[60]; float m_ap; }; struct Tm { hkVector4 z[4]; void setMulInverseMul(const void* a, const void* b) __asm__("fn_00c89c3c"); }; struct CM;
struct Ca { u8 z[12]; void init(const Shp* a, const Shp* b, const Tm& t) __asm__("fn_00eaff00"); void init2(const Shp* a, const Shp* b, const Tm& t) __asm__("fn_00eb021c"); };
struct CoA : hkReferencedObject { CM* m_cm; CoA(CM* c) : m_cm(c) {} virtual void a0(); }; struct ILC : CoA { ILC(CM* c) : CoA(c) {} virtual void a1(); };
struct GA : ILC { Ca m_c; float m_24, m_28; hkVector4 m_n __attribute__((aligned(16))); GA(const CB& a, const CB& b, CM* c); virtual void a2(); };
static inline float mn(float a, float b) { return __fsel(a - b, b, a); }
GA::GA(const CB& a, const CB& b, CM* c) : ILC(c) { const Shp* sa = a.m_s; const Shp* sb = b.m_s; Tm t; t.setMulInverseMul(a.m_m, b.m_m); if (sb->m_type != 3) m_c.init(sa, sb, t); else m_c.init2(sa, sb, t); m_n.zero(); m_n(3) = -1.0f; m_24 = -1.0f; m_28 = mn(a.root()->m_ap, b.root()->m_ap); }
// as ._ZN2GAC1ERK2CBS2_P2CM 00de7af0
// as ._ZN2GAC2ERK2CBS2_P2CM 00de7df8
