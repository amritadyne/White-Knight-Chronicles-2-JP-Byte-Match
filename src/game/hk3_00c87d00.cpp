// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c87d00 { char m_bool; hkBool_00c87d00() {} hkBool_00c87d00(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c87d00 { int m_finishing; };
struct hkThreadMemory_00c87d00 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c87d00* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c87d00 { hkBaseObject_00c87d00() { }  hkBaseObject_00c87d00(int) {} virtual ~hkBaseObject_00c87d00() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c87d00 : hkBaseObject_00c87d00 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00c87d00() { m_referenceCount = 1; } hkReferencedObject_00c87d00(const hkReferencedObject_00c87d00&) { m_referenceCount = 1; }
    hkReferencedObject_00c87d00(hkFinishLoadedObjectFlag_00c87d00) {}
    virtual ~hkReferencedObject_00c87d00() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c87d00* b = static_cast<hkReferencedObject_00c87d00*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c87d00* b = static_cast<hkReferencedObject_00c87d00*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c87d00> struct hkArray_00c87d00 { T_00c87d00* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c87d00() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c87d00(hkFinishLoadedObjectFlag_00c87d00) {}
  ~hkArray_00c87d00() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c87d00), 24); }
  T_00c87d00& operator[](int i) { return m_data[i]; } const T_00c87d00& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c87d00* begin() { return m_data; }
  void pushBack(const T_00c87d00& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c87d00)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { int fn_00bc8580(void* d, const void* s, u32 n); } static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); } struct St_00c87d00 { char* d; int n; int c; St_00c87d00(char* a, int b, int e) : d(a), n(b), c(e) {} St_00c87d00(const St_00c87d00&); ~St_00c87d00(); };
St_00c87d00 f_00c87d00(const St_00c87d00& a, const St_00c87d00& b) { const int l = a.n - 1; const int m = b.n - 1; char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b.d, m + 1); return St_00c87d00(p, l + m + 1, l + m + 1); }
// as ._Z10f_00c87d00RK11St_00c87d00S1_ 00c87d00
