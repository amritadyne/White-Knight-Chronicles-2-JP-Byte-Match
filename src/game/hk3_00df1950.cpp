// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df1950 { char m_bool; hkBool_00df1950() {} hkBool_00df1950(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df1950 { int m_finishing; };
struct hkThreadMemory_00df1950 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df1950* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df1950 {  virtual ~hkBaseObject_00df1950() {} virtual void __first_virtual(); };
struct hkReferencedObject_00df1950 : hkBaseObject_00df1950 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00df1950() { m_referenceCount = 1; } 
    hkReferencedObject_00df1950(hkFinishLoadedObjectFlag_00df1950) {}
    virtual ~hkReferencedObject_00df1950() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df1950* b = static_cast<hkReferencedObject_00df1950*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df1950* b = static_cast<hkReferencedObject_00df1950*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df1950> struct hkArray_00df1950 { T_00df1950* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df1950() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df1950(hkFinishLoadedObjectFlag_00df1950) {}
  ~hkArray_00df1950() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df1950), 24); }
  T_00df1950& operator[](int i) { return m_data[i]; } const T_00df1950& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df1950* begin() { return m_data; }
  void pushBack(const T_00df1950& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df1950)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum ST { S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, SA = 0x7fffffff }; struct Sh_00df1950 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual ST x() const; };
hkBool_00df1950 f_00df1950(const Sh_00df1950& s) { switch (s.x()) { case 0: case 1: case 2: case 6: case 7: case 8: case 9: case 12: case 13: case 14: case 15: return true; default: return false; } }
// as ._Z10f_00df1950RK11Sh_00df1950 00df1950
