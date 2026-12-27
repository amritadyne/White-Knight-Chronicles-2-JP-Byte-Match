// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf251c { char m_bool; hkBool_00cf251c() {} hkBool_00cf251c(bool b) { m_bool = b; }  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf251c { int m_finishing; };
struct hkThreadMemory_00cf251c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf251c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf251c {  virtual ~hkBaseObject_00cf251c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf251c : hkBaseObject_00cf251c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf251c() { m_referenceCount = 1; } 
    hkReferencedObject_00cf251c(hkFinishLoadedObjectFlag_00cf251c) {}
    virtual ~hkReferencedObject_00cf251c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf251c* b = static_cast<hkReferencedObject_00cf251c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf251c* b = static_cast<hkReferencedObject_00cf251c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf251c> struct hkArray_00cf251c { T_00cf251c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf251c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf251c(hkFinishLoadedObjectFlag_00cf251c) {}
  ~hkArray_00cf251c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf251c), 24); }
  T_00cf251c& operator[](int i) { return m_data[i]; } const T_00cf251c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf251c* begin() { return m_data; }
  void pushBack(const T_00cf251c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf251c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct PD_00cf251c : hkReferencedObject_00cf251c {}; struct OUT_00cf251c : hkReferencedObject_00cf251c { virtual void a(); }; struct PM_00cf251c { int m[3]; void ct() __asm__("fn_00cb8350"); PM_00cf251c() { ct(); } };
struct MM_00cf251c { hkArray_00cf251c<void*> m_a; PM_00cf251c m_i; int m_l; MM_00cf251c() : m_l(-1) {} }; struct PT_00cf251c : OUT_00cf251c { PD_00cf251c* m_d; MM_00cf251c m_12; PM_00cf251c m_40; int m_52; PT_00cf251c(PD_00cf251c* d); virtual void b(); };
PT_00cf251c::PT_00cf251c(PD_00cf251c* d) : m_d(d) { m_52 = 0; m_d->addReference(); }
// as ._ZN11PT_00cf251cC1EP11PD_00cf251c 00cf251c
// as ._ZN11PT_00cf251cC2EP11PD_00cf251c 00cf28b0
