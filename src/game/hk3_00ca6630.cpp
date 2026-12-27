// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca6630 { char m_bool; hkBool_00ca6630() {} hkBool_00ca6630(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca6630 { int m_finishing; };
struct hkThreadMemory_00ca6630 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca6630* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca6630 {  virtual ~hkBaseObject_00ca6630() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca6630 : hkBaseObject_00ca6630 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00ca6630() : m_referenceCount(1) {} hkReferencedObject_00ca6630(const hkReferencedObject_00ca6630&) { m_referenceCount = 1; }
    hkReferencedObject_00ca6630(hkFinishLoadedObjectFlag_00ca6630) {}
    virtual ~hkReferencedObject_00ca6630() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca6630* b = static_cast<hkReferencedObject_00ca6630*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca6630* b = static_cast<hkReferencedObject_00ca6630*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca6630> struct hkArray_00ca6630 { T_00ca6630* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca6630() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca6630(hkFinishLoadedObjectFlag_00ca6630) {}
  ~hkArray_00ca6630() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca6630), 24); }
  T_00ca6630& operator[](int i) { return m_data[i]; } const T_00ca6630& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca6630* begin() { return m_data; }
  void pushBack(const T_00ca6630& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca6630)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; struct Ca_00ca6630 { char* d; int n; int c; void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } void ss(int k, char v) { const int o = n; if (o < k) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; } }; struct AW_00ca6630 { u32 z[2]; Ca_00ca6630* m_8; int m_12; Rs sk(int o, int w); };
Rs AW_00ca6630::sk(int o, int w) { int p = m_12; switch (w) { case 0: p = o; break; case 1: p += o; break; case 2: p = m_8->n - o; break; } if (p < 0) return (Rs)1; if (p > m_8->n) { m_8->ss(p + 1, 0); m_8->n = p; } m_12 = p; return (Rs)0; }
// as ._ZN11AW_00ca66302skEii 00ca6630
