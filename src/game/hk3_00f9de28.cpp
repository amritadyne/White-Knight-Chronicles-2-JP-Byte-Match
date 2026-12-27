// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f9de28 { char m_bool; hkBool_00f9de28() {} hkBool_00f9de28(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f9de28 { int m_finishing; };
struct hkThreadMemory_00f9de28 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f9de28* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f9de28 {  virtual ~hkBaseObject_00f9de28() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f9de28 : hkBaseObject_00f9de28 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f9de28() : m_referenceCount(1) {} hkReferencedObject_00f9de28(const hkReferencedObject_00f9de28&) { m_referenceCount = 1; }
    hkReferencedObject_00f9de28(hkFinishLoadedObjectFlag_00f9de28) {}
    virtual ~hkReferencedObject_00f9de28() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f9de28* b = static_cast<hkReferencedObject_00f9de28*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f9de28* b = static_cast<hkReferencedObject_00f9de28*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f9de28> struct hkArray_00f9de28 { T_00f9de28* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f9de28() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f9de28(hkFinishLoadedObjectFlag_00f9de28) {}
  ~hkArray_00f9de28() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f9de28), 24); }
  T_00f9de28& operator[](int i) { return m_data[i]; } const T_00f9de28& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f9de28* begin() { return m_data; }
  void pushBack(const T_00f9de28& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f9de28)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_010571c4(void* a, int n, int s); 
int f_00f9de28(hkArray_00f9de28<float>& a, int n) { int j = 0; for (int i = 0; i < n; i++) { if (a[i] == a[i + 1]) { a[j] = a[i]; j++; } } a.m_data[j] = a.m_data[n]; { const int s = j + 1; const int c = a.m_capacityAndFlags & 0x3fffffff; if (s > c) fn_010571c4(&a, s > c * 2 ? s : c * 2, 4); a.m_size = s; } return n - j - 1; }
// as ._Z10f_00f9de28R16hkArray_00f9de28IfEi 00f9de28
