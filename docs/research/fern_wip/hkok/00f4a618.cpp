// flags: -O3 -fno-strict-aliasing -fno-exceptions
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
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct Ro { void rr() const __asm__("fn_01057224"); }; struct Rp { const Ro* p; ~Rp() { if (p) p->rr(); } }; struct M2 { void dc(void* p, int n, int c) __asm__("fn_01057194"); }; extern __thread M2* tls_m2 __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; ~Hk() { if (cap >= 0) tls_m2->dc(d, (cap & 0x3fffffff) * (int)sizeof(T), 24); } }; struct Bs { virtual ~Bs(); u16 a; u16 b; u32 z[5]; }; struct Wh { u32 a[56]; }; struct Vi : Bs { const Ro* m_28; const Ro *m_32, *m_36, *m_40, *m_44, *m_48, *m_52, *m_56, *m_60, *m_64, *m_68; Hk<Wh> m_72; u32 y[18]; const Ro* m_156; Hk<u8> m_160; u32 x[5]; Hk<u32> m_192; ~Vi(); static void operator delete(void* p) { tls_m2->dc(p, ((Vi*)p)->a, 11); } };
Vi::~Vi() { if (m_28) m_28->rr(); if (m_32) m_32->rr(); if (m_36) m_36->rr(); if (m_40) m_40->rr(); if (m_44) m_44->rr(); if (m_48) m_48->rr(); if (m_52) m_52->rr(); if (m_56) m_56->rr(); if (m_60) m_60->rr(); if (m_68) m_68->rr(); if (m_156) m_156->rr(); if (m_64) m_64->rr(); }
// as ._ZN2ViD0Ev 00f4a618
