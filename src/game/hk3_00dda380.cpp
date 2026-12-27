// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dda380 { char m_bool; hkBool_00dda380() {} hkBool_00dda380(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dda380 { int m_finishing; };
struct hkThreadMemory_00dda380 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dda380* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dda380 {  virtual ~hkBaseObject_00dda380() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dda380 : hkBaseObject_00dda380 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dda380() { m_referenceCount = 1; } hkReferencedObject_00dda380(const hkReferencedObject_00dda380&) { m_referenceCount = 1; }
    hkReferencedObject_00dda380(hkFinishLoadedObjectFlag_00dda380) {}
    virtual ~hkReferencedObject_00dda380() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dda380* b = static_cast<hkReferencedObject_00dda380*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dda380* b = static_cast<hkReferencedObject_00dda380*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dda380> struct hkArray_00dda380 { T_00dda380* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dda380() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dda380(hkFinishLoadedObjectFlag_00dda380) {}
  ~hkArray_00dda380() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dda380), 24); }
  T_00dda380& operator[](int i) { return m_data[i]; } const T_00dda380& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dda380* begin() { return m_data; }
  void pushBack(const T_00dda380& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dda380)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
 struct Ar_00dda380 { u32* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); u32& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(u32)); u32& r = d[n]; n++; return r; } void pb(const u32& v) { if (n == (c & 0x3fffffff)) rs(sizeof(u32)); d[n] = v; n++; } }; struct MM_00dda380 { u32 z[3]; Ar_00dda380 m_12; void a(u32 k); };
void MM_00dda380::a(u32 k) { u32& e = m_12.ex(); e = k << 8; }
// as ._ZN11MM_00dda3801aEj 00dda380
