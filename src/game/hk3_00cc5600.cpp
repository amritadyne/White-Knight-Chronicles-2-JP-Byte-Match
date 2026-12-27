// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cc5600 { char m_bool; hkBool_00cc5600() {} hkBool_00cc5600(bool b) { m_bool = b; } operator bool() const { return 0 != m_bool; } };
struct hkFinishLoadedObjectFlag_00cc5600 { int m_finishing; };
struct hkThreadMemory_00cc5600 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cc5600* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cc5600 {  virtual ~hkBaseObject_00cc5600() ; virtual void __first_virtual(); };
struct hkReferencedObject_00cc5600 : hkBaseObject_00cc5600 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cc5600() : m_referenceCount(1) {} hkReferencedObject_00cc5600(const hkReferencedObject_00cc5600&) { m_referenceCount = 1; }
    hkReferencedObject_00cc5600(hkFinishLoadedObjectFlag_00cc5600) {}
    virtual ~hkReferencedObject_00cc5600() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cc5600* b = static_cast<hkReferencedObject_00cc5600*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cc5600* b = static_cast<hkReferencedObject_00cc5600*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cc5600> struct hkArray_00cc5600 { T_00cc5600* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cc5600() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cc5600(hkFinishLoadedObjectFlag_00cc5600) {}
  ~hkArray_00cc5600() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cc5600), 24); }
  T_00cc5600& operator[](int i) { return m_data[i]; } const T_00cc5600& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cc5600* begin() { return m_data; }
  void pushBack(const T_00cc5600& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cc5600)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Nd_00cc5600; struct NA_00cc5600 { Nd_00cc5600** d; int n; int c; NA_00cc5600() : d(0), n(0), c(0x80000000) {} void rs(int k) __asm__("fn_00c86620"); void pb(Nd_00cc5600* v) { if (n == (c & 0x3fffffff)) rs(4); d[n++] = v; } }; struct Nd_00cc5600 { float m_0[8]; u16 m_32[8]; NA_00cc5600 m_48; double m_64; Nd_00cc5600* m_72; const void* m_76; u32 m_80, m_84; void rs() { for (int i = 0; i < 8; i++) { m_32[i] = m_0[i] = 0; } m_64 = 0; } Nd_00cc5600(Nd_00cc5600* p, const void* n, u32 x); };
Nd_00cc5600::Nd_00cc5600(Nd_00cc5600* p, const void* n, u32 x) : m_48(), m_72(p), m_76(n), m_80(0), m_84(x) { if (p) p->m_48.pb(this); rs(); }
// as ._ZN11Nd_00cc5600C2EPS_PKvj 00cc5600
