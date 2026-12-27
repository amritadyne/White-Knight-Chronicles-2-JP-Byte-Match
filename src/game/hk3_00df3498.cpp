// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df3498 { char m_bool; hkBool_00df3498() {} hkBool_00df3498(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df3498 { int m_finishing; };
struct hkThreadMemory_00df3498 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df3498* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df3498 { hkBaseObject_00df3498() {} virtual ~hkBaseObject_00df3498() ; virtual void __first_virtual(); };
struct hkReferencedObject_00df3498 : hkBaseObject_00df3498 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00df3498() { m_referenceCount = 1; } hkReferencedObject_00df3498(const hkReferencedObject_00df3498&) { m_referenceCount = 1; }
    hkReferencedObject_00df3498(hkFinishLoadedObjectFlag_00df3498) {}
    virtual ~hkReferencedObject_00df3498() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df3498* b = static_cast<hkReferencedObject_00df3498*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df3498* b = static_cast<hkReferencedObject_00df3498*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df3498> struct hkArray_00df3498 { T_00df3498* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df3498() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df3498(hkFinishLoadedObjectFlag_00df3498) {}
  ~hkArray_00df3498() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df3498), 24); }
  T_00df3498& operator[](int i) { return m_data[i]; } const T_00df3498& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df3498* begin() { return m_data; }
  void pushBack(const T_00df3498& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df3498)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
typedef hkFinishLoadedObjectFlag_00df3498 FF;
struct WO_00df3498 : hkReferencedObject_00df3498 { u32 z[38]; WO_00df3498(FF f) __asm__("fn_00e1fdfc"); virtual void w0(); };
template <class X_00df3498> struct SA_00df3498 { X_00df3498* d; u16 n, c; SA_00df3498() : d(0), n(0), c(0x8000) {} }; struct Mo_00df3498 : hkReferencedObject_00df3498 { u8 m_t; u8 z[277]; s16 m_g; Mo_00df3498(FF f) : hkReferencedObject_00df3498(f) { if (f.m_finishing) { union { float f; s16 h[2]; } u; u.f = 1.0f; m_g = u.h[0]; } } virtual void m0(); }; struct SP_00df3498 : Mo_00df3498 { SP_00df3498(FF f) : Mo_00df3498(f) { } virtual void m1(); }; struct BX_00df3498 : Mo_00df3498 { BX_00df3498(FF f) : Mo_00df3498(f) { } virtual void m1(); }; struct KF_00df3498 : Mo_00df3498 { KF_00df3498(FF f) : Mo_00df3498(f) { } virtual void m1(); }; struct FX_00df3498 : Mo_00df3498 { FX_00df3498(FF f) : Mo_00df3498(f) { } virtual void m1(); }; struct CH_00df3498 : Mo_00df3498 { CH_00df3498(FF f) : Mo_00df3498(f) { } virtual void m1(); }; struct TB_00df3498 : BX_00df3498 { TB_00df3498(FF f) : BX_00df3498(f) {} virtual void m1(); }; struct RM_00df3498 : KF_00df3498 { RM_00df3498(FF f) : KF_00df3498(f) {} virtual void r0(); }; struct KG_00df3498 : Mo_00df3498 { KG_00df3498(FF f) : Mo_00df3498(f) { if (f.m_finishing) { } } virtual void m1(); }; struct MX_00df3498 : KF_00df3498 { MX_00df3498(FF f) : KF_00df3498(f) { } virtual void m2(); };
struct EN_00df3498 : WO_00df3498 { u32 z0[2]; SA_00df3498<int> m_168; hkArray_00df3498<int> m_176, m_188; u32 z1[6]; MX_00df3498 m_224; SA_00df3498<int> m_512; SA_00df3498<void*> m_520; EN_00df3498(FF f); virtual void e0(); };
EN_00df3498::EN_00df3498(FF f) : WO_00df3498(f), m_224(f) { if (f.m_finishing) { void* m = &m_224; switch (m_224.m_t) { case 2: new (m) SP_00df3498(f); break; case 3: new (m) BX_00df3498(f); break; case 4: new (m) KF_00df3498(f); break; case 5: new (m) FX_00df3498(f); break; case 6: new (m) TB_00df3498(f); break; case 7: new (m) CH_00df3498(f); break; } } }
// as ._ZN11EN_00df3498C1E33hkFinishLoadedObjectFlag_00df3498 00df3498
// as ._ZN11EN_00df3498C2E33hkFinishLoadedObjectFlag_00df3498 00df3670
