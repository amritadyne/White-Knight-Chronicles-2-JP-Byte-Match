// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca6788 { char m_bool; hkBool_00ca6788() {} hkBool_00ca6788(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca6788 { int m_finishing; };
struct hkThreadMemory_00ca6788 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca6788* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca6788 {  virtual ~hkBaseObject_00ca6788() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca6788 : hkBaseObject_00ca6788 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca6788() { m_referenceCount = 1; } 
    hkReferencedObject_00ca6788(hkFinishLoadedObjectFlag_00ca6788) {}
    virtual ~hkReferencedObject_00ca6788() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca6788* b = static_cast<hkReferencedObject_00ca6788*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca6788* b = static_cast<hkReferencedObject_00ca6788*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca6788> struct hkArray_00ca6788 { T_00ca6788* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca6788() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca6788(hkFinishLoadedObjectFlag_00ca6788) {}
  ~hkArray_00ca6788() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca6788), 24); }
  T_00ca6788& operator[](int i) { return m_data[i]; } const T_00ca6788& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca6788* begin() { return m_data; }
  void pushBack(const T_00ca6788& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca6788)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00c86d2c(void* d, const void* s, int n); struct Ca_00ca6788 { char* d; int n; int c; void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } }; struct AW_00ca6788 : hkReferencedObject_00ca6788 { Ca_00ca6788* m_8; int m_12; int w(const void* b, int n); };
int AW_00ca6788::w(const void* b, int n) { const int av = m_8->n - m_12; if (av < n) { const int k = m_8->n + n - av; m_8->rv(k + 1); m_8->n = k; m_8->d[k] = 0; } else { if ((m_8->c & 0x3fffffff) > m_8->n) m_8->d[m_8->n] = 0; } fn_00c86d2c(m_8->d + m_12, b, n); m_12 += n; return n; }
// as ._ZN11AW_00ca67881wEPKvi 00ca6788
