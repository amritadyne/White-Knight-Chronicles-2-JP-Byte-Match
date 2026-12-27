// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da8c98 { char m_bool; hkBool_00da8c98() {} hkBool_00da8c98(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da8c98 { int m_finishing; };
struct hkThreadMemory_00da8c98 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da8c98* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da8c98 {  virtual ~hkBaseObject_00da8c98() ; virtual void __first_virtual(); };
struct hkReferencedObject_00da8c98 : hkBaseObject_00da8c98 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00da8c98() { m_referenceCount = 1; } hkReferencedObject_00da8c98(const hkReferencedObject_00da8c98&) { m_referenceCount = 1; }
    hkReferencedObject_00da8c98(hkFinishLoadedObjectFlag_00da8c98) {}
    virtual ~hkReferencedObject_00da8c98() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da8c98* b = static_cast<hkReferencedObject_00da8c98*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da8c98* b = static_cast<hkReferencedObject_00da8c98*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da8c98> struct hkArray_00da8c98 { T_00da8c98* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da8c98() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da8c98(hkFinishLoadedObjectFlag_00da8c98) {}
  ~hkArray_00da8c98() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da8c98), 24); }
  T_00da8c98& operator[](int i) { return m_data[i]; } const T_00da8c98& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da8c98* begin() { return m_data; }
  void pushBack(const T_00da8c98& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da8c98)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct FL_00da8c98 { void* h; int n; }; struct TH_00da8c98 { u32 z[9]; int mx; FL_00da8c98 fl[9]; void sl(int r, void* p, int c) __asm__("fn_00c8e590"); void dl(void* p, int c) { if (fl[1].n < mx) { FL_00da8c98& l = fl[1]; void** q = (void**)p; l.n++; *q = l.h; l.h = q; } else sl(1, p, c); } };
struct PC_00da8c98 { virtual ~PC_00da8c98(); virtual void p0(); void operator delete(void* p) { ((TH_00da8c98*)TM)->dl(p, 32); } };
PC_00da8c98::~PC_00da8c98() {}
// as ._ZN11PC_00da8c98D0Ev 00da8c98
