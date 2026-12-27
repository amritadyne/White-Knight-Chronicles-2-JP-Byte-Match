// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca61a4 { char m_bool; hkBool_00ca61a4() {} hkBool_00ca61a4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca61a4 { int m_finishing; };
struct hkThreadMemory_00ca61a4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca61a4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca61a4 {  virtual ~hkBaseObject_00ca61a4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca61a4 : hkBaseObject_00ca61a4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca61a4() { m_referenceCount = 1; } 
    hkReferencedObject_00ca61a4(hkFinishLoadedObjectFlag_00ca61a4) {}
    virtual ~hkReferencedObject_00ca61a4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca61a4* b = static_cast<hkReferencedObject_00ca61a4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca61a4* b = static_cast<hkReferencedObject_00ca61a4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca61a4> struct hkArray_00ca61a4 { T_00ca61a4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca61a4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca61a4(hkFinishLoadedObjectFlag_00ca61a4) {}
  ~hkArray_00ca61a4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca61a4), 24); }
  T_00ca61a4& operator[](int i) { return m_data[i]; } const T_00ca61a4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca61a4* begin() { return m_data; }
  void pushBack(const T_00ca61a4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca61a4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ca_00ca61a4 { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } }; struct SW_00ca61a4 { u32 z[2]; Ca_00ca61a4* m_8; int m_12; void c(); };
void SW_00ca61a4::c() { m_8->n = 0; m_12 = 0; m_8->rv(m_8->n + 1); m_8->d[m_8->n] = 0; }
// as ._ZN11SW_00ca61a41cEv 00ca61a4
