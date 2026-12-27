// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f4a618 { char m_bool; hkBool_00f4a618() {} hkBool_00f4a618(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f4a618 { int m_finishing; };
struct hkThreadMemory_00f4a618 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f4a618* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f4a618 { hkBaseObject_00f4a618() {} virtual ~hkBaseObject_00f4a618() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f4a618 : hkBaseObject_00f4a618 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f4a618() { m_referenceCount = 1; } 
    hkReferencedObject_00f4a618(hkFinishLoadedObjectFlag_00f4a618) {}
    virtual ~hkReferencedObject_00f4a618() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f4a618* b = static_cast<hkReferencedObject_00f4a618*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f4a618* b = static_cast<hkReferencedObject_00f4a618*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f4a618> struct hkArray_00f4a618 { T_00f4a618* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f4a618() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f4a618(hkFinishLoadedObjectFlag_00f4a618) {}
  ~hkArray_00f4a618() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f4a618), 24); }
  T_00f4a618& operator[](int i) { return m_data[i]; } const T_00f4a618& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f4a618* begin() { return m_data; }
  void pushBack(const T_00f4a618& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f4a618)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ro_00f4a618 { void rr() const __asm__("fn_01057224"); }; struct Rp_00f4a618 { const Ro_00f4a618* p; ~Rp_00f4a618() { if (p) p->rr(); } }; struct M2_00f4a618 { void dc(void* p, int n, int c) __asm__("fn_01057194"); }; extern __thread M2_00f4a618* tls_m2 __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T_00f4a618> struct Hk_00f4a618 { T_00f4a618* d; int n; int cap; ~Hk_00f4a618() { if (cap >= 0) tls_m2->dc(d, (cap & 0x3fffffff) * (int)sizeof(T_00f4a618), 24); } }; struct Bs_00f4a618 { virtual ~Bs_00f4a618(); u16 a; u16 b; u32 z[5]; }; struct Wh_00f4a618 { u32 a[56]; }; struct Vi_00f4a618 : Bs_00f4a618 { const Ro_00f4a618* m_28; const Ro_00f4a618 *m_32, *m_36, *m_40, *m_44, *m_48, *m_52, *m_56, *m_60, *m_64, *m_68; Hk_00f4a618<Wh_00f4a618> m_72; u32 y[18]; const Ro_00f4a618* m_156; Hk_00f4a618<u8> m_160; u32 x[5]; Hk_00f4a618<u32> m_192; ~Vi_00f4a618(); static void operator delete(void* p) { tls_m2->dc(p, ((Vi_00f4a618*)p)->a, 11); } };
Vi_00f4a618::~Vi_00f4a618() { if (m_28) m_28->rr(); if (m_32) m_32->rr(); if (m_36) m_36->rr(); if (m_40) m_40->rr(); if (m_44) m_44->rr(); if (m_48) m_48->rr(); if (m_52) m_52->rr(); if (m_56) m_56->rr(); if (m_60) m_60->rr(); if (m_68) m_68->rr(); if (m_156) m_156->rr(); if (m_64) m_64->rr(); }
// as ._ZN11Vi_00f4a618D0Ev 00f4a618
