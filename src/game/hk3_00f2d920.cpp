// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f2d920 { char m_bool; hkBool_00f2d920() {} hkBool_00f2d920(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f2d920 { int m_finishing; };
struct hkThreadMemory_00f2d920 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f2d920* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f2d920 { hkBaseObject_00f2d920() {} virtual ~hkBaseObject_00f2d920() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f2d920 : hkBaseObject_00f2d920 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f2d920() : m_referenceCount(1) {} 
    hkReferencedObject_00f2d920(hkFinishLoadedObjectFlag_00f2d920) {}
    virtual ~hkReferencedObject_00f2d920() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f2d920* b = static_cast<hkReferencedObject_00f2d920*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f2d920* b = static_cast<hkReferencedObject_00f2d920*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f2d920> struct hkArray_00f2d920 { T_00f2d920* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f2d920() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f2d920(hkFinishLoadedObjectFlag_00f2d920) {}
  ~hkArray_00f2d920() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f2d920), 24); }
  T_00f2d920& operator[](int i) { return m_data[i]; } const T_00f2d920& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f2d920* begin() { return m_data; }
  void pushBack(const T_00f2d920& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f2d920)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ar_00f2d920 { void** d; int n; int c; void operator=(const Ar_00f2d920& o) { const int m = c & 0x3fffffff; if (m < o.n) { if (c >= 0) TM->deallocateChunk(d, m * sizeof(void*), 24); d = (void**)TM->allocateChunk(o.n * sizeof(void*), 24); c = o.n | (c & 0x40000000); } const int k = o.n; n = k; void** p = d; void* const* s = o.d; for (int i = 0; i < k; i++) p[i] = s[i]; } }; struct PS_00f2d920 { u32 z[17]; void c0(const PS_00f2d920& o) __asm__("fn_00e6dad0"); }; struct PC_00f2d920 : PS_00f2d920 { Ar_00f2d920 m_68; void c(const PC_00f2d920& o); };
void PC_00f2d920::c(const PC_00f2d920& o) { c0(o); m_68 = o.m_68; }
// as ._ZN11PC_00f2d9201cERKS_ 00f2d920
