// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c87c1c { char m_bool; hkBool_00c87c1c() {} hkBool_00c87c1c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c87c1c { int m_finishing; };
struct hkThreadMemory_00c87c1c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c87c1c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c87c1c { hkBaseObject_00c87c1c() { }  hkBaseObject_00c87c1c(int) {} virtual ~hkBaseObject_00c87c1c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c87c1c : hkBaseObject_00c87c1c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00c87c1c() { m_referenceCount = 1; } hkReferencedObject_00c87c1c(const hkReferencedObject_00c87c1c&) { m_referenceCount = 1; }
    hkReferencedObject_00c87c1c(hkFinishLoadedObjectFlag_00c87c1c) {}
    virtual ~hkReferencedObject_00c87c1c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c87c1c* b = static_cast<hkReferencedObject_00c87c1c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c87c1c* b = static_cast<hkReferencedObject_00c87c1c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c87c1c> struct hkArray_00c87c1c { T_00c87c1c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c87c1c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c87c1c(hkFinishLoadedObjectFlag_00c87c1c) {}
  ~hkArray_00c87c1c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c87c1c), 24); }
  T_00c87c1c& operator[](int i) { return m_data[i]; } const T_00c87c1c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c87c1c* begin() { return m_data; }
  void pushBack(const T_00c87c1c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c87c1c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { int fn_00bc8710(const char*); int fn_00bc8580(void* d, const void* s, u32 n); } static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); } struct St_00c87c1c { char* d; int n; int c; St_00c87c1c(char* a, int b, int e) : d(a), n(b), c(e) {} St_00c87c1c(const St_00c87c1c&); ~St_00c87c1c(); };
St_00c87c1c f_00c87c1c(const St_00c87c1c& a, const char* b) { const int m = fn_00bc8710(b); const int l = a.n - 1; char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b, m + 1); return St_00c87c1c(p, l + m + 1, l + m + 1); }
