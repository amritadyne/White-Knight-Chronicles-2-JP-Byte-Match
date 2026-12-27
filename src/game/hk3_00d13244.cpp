// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d13244 { char m_bool; hkBool_00d13244() {} hkBool_00d13244(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d13244 { int m_finishing; };
struct hkThreadMemory_00d13244 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d13244* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d13244 {  virtual ~hkBaseObject_00d13244() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d13244 : hkBaseObject_00d13244 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d13244() { m_referenceCount = 1; } 
    hkReferencedObject_00d13244(hkFinishLoadedObjectFlag_00d13244) {}
    virtual ~hkReferencedObject_00d13244() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d13244* b = static_cast<hkReferencedObject_00d13244*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d13244* b = static_cast<hkReferencedObject_00d13244*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d13244> struct hkArray_00d13244 { T_00d13244* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d13244() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d13244(hkFinishLoadedObjectFlag_00d13244) {}
  ~hkArray_00d13244() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d13244), 24); }
  T_00d13244& operator[](int i) { return m_data[i]; } const T_00d13244& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d13244* begin() { return m_data; }
  void pushBack(const T_00d13244& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d13244)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" char* fn_00c87a30(const char* s); struct RH_00d13244 { u8 z[17]; hkBool_00d13244 m_17; char* m_20; void s(const char* n); };
void RH_00d13244::s(const char* n) { if (m_20 && m_17) TM->freeStack(m_20); if (n) { m_20 = fn_00c87a30(n); m_17 = true; } else { m_20 = 0; m_17 = false; } }
// as ._ZN11RH_00d132441sEPKc 00d13244
