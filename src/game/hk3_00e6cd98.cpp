// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6cd98_00e6cd98 { char m_bool; hkBool_00e6cd98_00e6cd98() {} hkBool_00e6cd98_00e6cd98(bool b) : m_bool(b) {}  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6cd98_00e6cd98 { int m_finishing; };
struct hkThreadMemory_00e6cd98_00e6cd98 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6cd98_00e6cd98* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6cd98_00e6cd98 { hkBaseObject_00e6cd98_00e6cd98() {} virtual ~hkBaseObject_00e6cd98_00e6cd98() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6cd98_00e6cd98 : hkBaseObject_00e6cd98_00e6cd98 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e6cd98_00e6cd98() : m_referenceCount(1) {} 
    hkReferencedObject_00e6cd98_00e6cd98(hkFinishLoadedObjectFlag_00e6cd98_00e6cd98) {}
    virtual ~hkReferencedObject_00e6cd98_00e6cd98() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6cd98_00e6cd98* b = static_cast<hkReferencedObject_00e6cd98_00e6cd98*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6cd98_00e6cd98* b = static_cast<hkReferencedObject_00e6cd98_00e6cd98*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6cd98_00e6cd98> struct hkArray_00e6cd98_00e6cd98 { T_00e6cd98_00e6cd98* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6cd98_00e6cd98() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6cd98_00e6cd98(hkFinishLoadedObjectFlag_00e6cd98_00e6cd98) {}
  ~hkArray_00e6cd98_00e6cd98() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6cd98_00e6cd98), 24); }
  T_00e6cd98_00e6cd98& operator[](int i) { return m_data[i]; } const T_00e6cd98_00e6cd98& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6cd98_00e6cd98* begin() { return m_data; }
  void pushBack(const T_00e6cd98_00e6cd98& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6cd98_00e6cd98)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ow_00e6cd98_00e6cd98 : hkReferencedObject_00e6cd98_00e6cd98 { int a, b, c, d;  virtual void o0(); virtual ~Ow_00e6cd98_00e6cd98() { }  int zz; }; struct Ag_00e6cd98_00e6cd98 : hkReferencedObject_00e6cd98_00e6cd98 { virtual void g0(); virtual void g1(); virtual void g2(); virtual void g3(); virtual void cleanup(Ow_00e6cd98_00e6cd98& o); };
struct Ph_00e6cd98_00e6cd98 : hkReferencedObject_00e6cd98_00e6cd98 { virtual ~Ph_00e6cd98_00e6cd98() __asm__("fn_00e029c0"); virtual void p0(); }; struct SPh_00e6cd98_00e6cd98 : Ph_00e6cd98_00e6cd98 { u32 z[82]; virtual ~SPh_00e6cd98_00e6cd98() {} virtual void p1(); };
struct Det_00e6cd98_00e6cd98 { Ag_00e6cd98_00e6cd98* m_a; void* m_b; };
struct CP_00e6cd98_00e6cd98 : SPh_00e6cd98_00e6cd98 { hkArray_00e6cd98_00e6cd98<Det_00e6cd98_00e6cd98> m_d; virtual ~CP_00e6cd98_00e6cd98(); virtual void p2(); void operator delete(void* p) { hkReferencedObject_00e6cd98_00e6cd98* b = static_cast<hkReferencedObject_00e6cd98_00e6cd98*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 49); } };
CP_00e6cd98_00e6cd98::~CP_00e6cd98_00e6cd98() { Ow_00e6cd98_00e6cd98 o; hkArray_00e6cd98_00e6cd98<Det_00e6cd98_00e6cd98>& d = m_d; for (int i = d.m_size - 1; i >= 0; i--) d[i].m_a->cleanup(o); d.m_size = 0; }
// as ._ZN20CP_00e6cd98_00e6cd98D0Ev 00e6cd98
