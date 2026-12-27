// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f9a300 { char m_bool; hkBool_00f9a300() {} hkBool_00f9a300(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f9a300 { int m_finishing; };
struct hkThreadMemory_00f9a300 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f9a300* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f9a300 {  virtual ~hkBaseObject_00f9a300() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f9a300 : hkBaseObject_00f9a300 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f9a300() : m_referenceCount(1) {} 
    hkReferencedObject_00f9a300(hkFinishLoadedObjectFlag_00f9a300) {}
    virtual ~hkReferencedObject_00f9a300() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f9a300* b = static_cast<hkReferencedObject_00f9a300*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f9a300* b = static_cast<hkReferencedObject_00f9a300*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f9a300> struct hkArray_00f9a300 { T_00f9a300* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f9a300() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f9a300(hkFinishLoadedObjectFlag_00f9a300) {}
  ~hkArray_00f9a300() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f9a300), 24); }
  T_00f9a300& operator[](int i) { return m_data[i]; } const T_00f9a300& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f9a300* begin() { return m_data; }
  void pushBack(const T_00f9a300& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f9a300)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ca_00f9a300 { char* d; int n; int c; void rr(int k, int s) __asm__("fn_010571c4"); void rv(int k, int s) { const int o = c & 0x3fffffff; if (k > o) { const int c2 = 2 * o; rr(k < c2 ? c2 : k, s); } } void ss(int k, int s) { rv(k, s); n = k; } }; struct An_00f9a300 { u32 z[4]; int m_16, m_20; }; struct Bi_00f9a300 { u32 z; const An_00f9a300* m_4; }; struct AC_00f9a300 { u32 z[4]; Ca_00f9a300 m_16, m_28; const Bi_00f9a300* m_40; void sb(const Bi_00f9a300* b); }; extern "C" void fn_010574d4(void* d, int v, int n);
void AC_00f9a300::sb(const Bi_00f9a300* b) { m_40 = b; Ca_00f9a300& p = m_16; p.rv(16, 1); p.ss(b->m_4->m_16, 1); Ca_00f9a300& q = m_28; q.rv(16, 1); q.ss(b->m_4->m_20, 1); fn_010574d4(p.d, 255, p.n); fn_010574d4(q.d, 255, q.n); }
// as ._ZN11AC_00f9a3002sbEPK11Bi_00f9a300 00f9a300
