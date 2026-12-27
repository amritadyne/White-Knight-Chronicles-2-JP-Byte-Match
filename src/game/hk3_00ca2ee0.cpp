// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca2ee0 { char m_bool; hkBool_00ca2ee0() {} hkBool_00ca2ee0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca2ee0 { int m_finishing; };
struct hkThreadMemory_00ca2ee0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca2ee0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca2ee0 {  virtual ~hkBaseObject_00ca2ee0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca2ee0 : hkBaseObject_00ca2ee0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca2ee0() { m_referenceCount = 1; } 
    hkReferencedObject_00ca2ee0(hkFinishLoadedObjectFlag_00ca2ee0) {}
    virtual ~hkReferencedObject_00ca2ee0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca2ee0* b = static_cast<hkReferencedObject_00ca2ee0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca2ee0* b = static_cast<hkReferencedObject_00ca2ee0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca2ee0> struct hkArray_00ca2ee0 { T_00ca2ee0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca2ee0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca2ee0(hkFinishLoadedObjectFlag_00ca2ee0) {}
  ~hkArray_00ca2ee0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca2ee0), 24); }
  T_00ca2ee0& operator[](int i) { return m_data[i]; } const T_00ca2ee0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca2ee0* begin() { return m_data; }
  void pushBack(const T_00ca2ee0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca2ee0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wr_00ca2ee0 : hkReferencedObject_00ca2ee0 { virtual void o0(); virtual int wr(const char* s, int n); virtual void fl(); }; extern "C" int fn_00c86adc(const char* s); struct Os_00ca2ee0 { u32 z[2]; Wr_00ca2ee0* m_8; Os_00ca2ee0& pf(float f); };
extern "C" int fn_00c87090(char* b, int n, const char* f, ...);
Os_00ca2ee0& Os_00ca2ee0::pf(float f) { char b[10024]; fn_00c87090(b, 10024, "%f", f); m_8->wr(b, fn_00c86adc(b)); return *this; }
// as ._ZN11Os_00ca2ee02pfEf 00ca2ee0
