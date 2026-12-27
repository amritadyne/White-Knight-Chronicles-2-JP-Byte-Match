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
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
typedef hkFinishLoadedObjectFlag FF;
struct WO : hkReferencedObject { u32 z[38]; WO(FF f) __asm__("fn_00e1fdfc"); virtual void w0(); };
template <class X> struct SA { X* d; u16 n, c; SA() : d(0), n(0), c(0x8000) {} }; struct Mo : hkReferencedObject { u8 m_t; u8 z[277]; s16 m_g; Mo(FF f) : hkReferencedObject(f) { if (f.m_finishing) { union { float f; s16 h[2]; } u; u.f = 1.0f; m_g = u.h[0]; } } virtual void m0(); }; struct SP : Mo { SP(FF f) : Mo(f) { } virtual void m1(); }; struct BX : Mo { BX(FF f) : Mo(f) { } virtual void m1(); }; struct KF : Mo { KF(FF f) : Mo(f) { } virtual void m1(); }; struct FX : Mo { FX(FF f) : Mo(f) { } virtual void m1(); }; struct CH : Mo { CH(FF f) : Mo(f) { } virtual void m1(); }; struct TB : BX { TB(FF f) : BX(f) {} virtual void m1(); }; struct RM : KF { RM(FF f) : KF(f) {} virtual void r0(); }; struct KG : Mo { KG(FF f) : Mo(f) { if (f.m_finishing) { } } virtual void m1(); }; struct MX : KF { MX(FF f) : KF(f) { } virtual void m2(); };
struct EN : WO { u32 z0[2]; SA<int> m_168; hkArray<int> m_176, m_188; u32 z1[6]; MX m_224; SA<int> m_512; SA<void*> m_520; EN(FF f); virtual void e0(); };
EN::EN(FF f) : WO(f), m_224(f) { if (f.m_finishing) { void* m = &m_224; switch (m_224.m_t) { case 2: new (m) SP(f); break; case 3: new (m) BX(f); break; case 4: new (m) KF(f); break; case 5: new (m) FX(f); break; case 6: new (m) TB(f); break; case 7: new (m) CH(f); break; } } }
// as ._ZN2ENC1E24hkFinishLoadedObjectFlag 00df3498
// as ._ZN2ENC2E24hkFinishLoadedObjectFlag 00df3670
