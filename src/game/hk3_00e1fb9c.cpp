// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e1fb9c { char m_bool; hkBool_00e1fb9c() {} hkBool_00e1fb9c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1fb9c { int m_finishing; };
struct hkThreadMemory_00e1fb9c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1fb9c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1fb9c { hkBaseObject_00e1fb9c() {} virtual ~hkBaseObject_00e1fb9c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1fb9c : hkBaseObject_00e1fb9c {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e1fb9c() { m_referenceCount = 1; } 
    hkReferencedObject_00e1fb9c(hkFinishLoadedObjectFlag_00e1fb9c) {}
    virtual ~hkReferencedObject_00e1fb9c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1fb9c* b = static_cast<hkReferencedObject_00e1fb9c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1fb9c* b = static_cast<hkReferencedObject_00e1fb9c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1fb9c> struct hkArray_00e1fb9c { T_00e1fb9c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1fb9c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1fb9c(hkFinishLoadedObjectFlag_00e1fb9c) {}
  ~hkArray_00e1fb9c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1fb9c), 24); }
  T_00e1fb9c& operator[](int i) { return m_data[i]; } const T_00e1fb9c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1fb9c* begin() { return m_data; }
  void pushBack(const T_00e1fb9c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1fb9c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pp_00e1fb9c { int k; u32 y; unsigned long long v; }; struct Ar_00e1fb9c { Pp_00e1fb9c* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); Pp_00e1fb9c& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(Pp_00e1fb9c)); Pp_00e1fb9c& r = d[n]; n++; return r; } void pb(const Pp_00e1fb9c& v) { if (n == (c & 0x3fffffff)) rs(sizeof(Pp_00e1fb9c)); d[n] = v; n++; } }; struct WO_00e1fb9c { u32 z[30]; Ar_00e1fb9c m_120; void a(int k, unsigned long long v); };
void WO_00e1fb9c::a(int k, unsigned long long v) { Ar_00e1fb9c& a = m_120; for (int i = 0; i < a.n; i++) if (a.d[i].k == k) return; Pp_00e1fb9c& r = a.ex(); r.v = v; r.k = k; }
// as ._ZN11WO_00e1fb9c1aEiy 00e1fb9c
