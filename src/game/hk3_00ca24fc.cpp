// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca24fc { char m_bool; hkBool_00ca24fc() {} hkBool_00ca24fc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca24fc { int m_finishing; };
struct hkThreadMemory_00ca24fc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca24fc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca24fc {  virtual ~hkBaseObject_00ca24fc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca24fc : hkBaseObject_00ca24fc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca24fc() { m_referenceCount = 1; } 
    hkReferencedObject_00ca24fc(hkFinishLoadedObjectFlag_00ca24fc) {}
    virtual ~hkReferencedObject_00ca24fc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca24fc* b = static_cast<hkReferencedObject_00ca24fc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca24fc* b = static_cast<hkReferencedObject_00ca24fc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca24fc> struct hkArray_00ca24fc { T_00ca24fc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca24fc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca24fc(hkFinishLoadedObjectFlag_00ca24fc) {}
  ~hkArray_00ca24fc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca24fc), 24); }
  T_00ca24fc& operator[](int i) { return m_data[i]; } const T_00ca24fc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca24fc* begin() { return m_data; }
  void pushBack(const T_00ca24fc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca24fc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wr_00ca24fc : hkReferencedObject_00ca24fc { virtual void o0(); virtual int wr(const char* s, int n); virtual void fl(); }; extern "C" int fn_00c86adc(const char* s); struct Os_00ca24fc { u32 z[2]; Wr_00ca24fc* m_8; Os_00ca24fc& pf(float f); };
Os_00ca24fc& f_00ca24fc(Os_00ca24fc& o) { const char* s = "\r\n"; o.m_8->wr(s, fn_00c86adc(s)); o.m_8->fl(); return o; }
// as ._Z10f_00ca24fcR11Os_00ca24fc 00ca24fc
