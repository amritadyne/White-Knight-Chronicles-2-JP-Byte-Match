// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca5674 { char m_bool; hkBool_00ca5674() {} hkBool_00ca5674(bool b) { m_bool = b; } void operator=(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca5674 { int m_finishing; };
struct hkThreadMemory_00ca5674 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca5674* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca5674 { hkBaseObject_00ca5674() {} virtual ~hkBaseObject_00ca5674() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca5674 : hkBaseObject_00ca5674 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca5674() : m_referenceCount(1) {} hkReferencedObject_00ca5674(const hkReferencedObject_00ca5674&) { m_referenceCount = 1; }
    hkReferencedObject_00ca5674(hkFinishLoadedObjectFlag_00ca5674) {}
    virtual ~hkReferencedObject_00ca5674() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca5674* b = static_cast<hkReferencedObject_00ca5674*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca5674* b = static_cast<hkReferencedObject_00ca5674*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca5674> struct hkArray_00ca5674 { T_00ca5674* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca5674() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca5674(hkFinishLoadedObjectFlag_00ca5674) {}
  ~hkArray_00ca5674() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca5674), 24); }
  T_00ca5674& operator[](int i) { return m_data[i]; } const T_00ca5674& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca5674* begin() { return m_data; }
  void pushBack(const T_00ca5674& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca5674)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Skt_00ca5674; struct SRd_00ca5674 : hkReferencedObject_00ca5674 { virtual ~SRd_00ca5674() {} virtual void sr(); }; struct RA_00ca5674 : SRd_00ca5674 { Skt_00ca5674* m_s; RA_00ca5674() : m_s(0) {} virtual ~RA_00ca5674() {} virtual void k(); };
struct SWr_00ca5674 : hkReferencedObject_00ca5674 { virtual ~SWr_00ca5674() {} virtual void sw(); }; struct WA_00ca5674 : SWr_00ca5674 { Skt_00ca5674* m_s; WA_00ca5674(Skt_00ca5674* s = 0) : m_s(s) {} virtual ~WA_00ca5674() {} virtual void k(); };
struct Skt_00ca5674 : hkReferencedObject_00ca5674 { RA_00ca5674 m_r; WA_00ca5674 m_w; Skt_00ca5674(); virtual ~Skt_00ca5674() {} virtual void s(); static hkBool_00ca5674 s_ok; static void (*s_fn)(); };
struct PS3_00ca5674 : Skt_00ca5674 { int m_h; virtual ~PS3_00ca5674(); virtual void p(); };
extern "C" int fn_010584a8(int);
PS3_00ca5674::~PS3_00ca5674() { if (m_h != -1) { fn_010584a8(m_h); m_h = -1; } }
// as ._ZN12PS3_00ca5674D1Ev 00ca5674
// as ._ZN12PS3_00ca5674D2Ev 00ca5714
