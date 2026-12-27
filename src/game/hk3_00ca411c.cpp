// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca411c { char m_bool; hkBool_00ca411c() {} hkBool_00ca411c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca411c { int m_finishing; };
struct hkThreadMemory_00ca411c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca411c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca411c { hkBaseObject_00ca411c() {} virtual ~hkBaseObject_00ca411c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00ca411c : hkBaseObject_00ca411c {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00ca411c() { m_referenceCount = 1; } 
    hkReferencedObject_00ca411c(hkFinishLoadedObjectFlag_00ca411c) {}
    virtual ~hkReferencedObject_00ca411c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca411c* b = static_cast<hkReferencedObject_00ca411c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca411c* b = static_cast<hkReferencedObject_00ca411c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca411c> struct hkArray_00ca411c { T_00ca411c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca411c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca411c(hkFinishLoadedObjectFlag_00ca411c) {}
  ~hkArray_00ca411c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca411c), 24); }
  T_00ca411c& operator[](int i) { return m_data[i]; } const T_00ca411c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca411c* begin() { return m_data; }
  void pushBack(const T_00ca411c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca411c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum R { A, B }; struct SR_00ca411c : hkReferencedObject_00ca411c { u32 z; int m_12; int m_16; R s(int o, int w); };
R SR_00ca411c::s(int o, int w) { int p; switch (w) { case 0: p = o; break; case 1: p = m_12 + o; break; case 2: p = m_16 - o; break; default: p = -1; } R r = B; if (p < 0) p = 0; else if (p > m_16) p = m_16; else r = A; m_12 = p; return r; }
// as ._ZN11SR_00ca411c1sEii 00ca411c
