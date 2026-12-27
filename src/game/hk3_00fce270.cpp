// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fce270 { char m_bool; hkBool_00fce270() {} hkBool_00fce270(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fce270 { int m_finishing; };
struct hkThreadMemory_00fce270 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fce270* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fce270 {  virtual ~hkBaseObject_00fce270() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fce270 : hkBaseObject_00fce270 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fce270() { m_referenceCount = 1; } 
    hkReferencedObject_00fce270(hkFinishLoadedObjectFlag_00fce270) {}
    virtual ~hkReferencedObject_00fce270() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fce270* b = static_cast<hkReferencedObject_00fce270*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fce270* b = static_cast<hkReferencedObject_00fce270*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fce270> struct hkArray_00fce270 { T_00fce270* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fce270() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fce270(hkFinishLoadedObjectFlag_00fce270) {}
  ~hkArray_00fce270() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fce270), 24); }
  T_00fce270& operator[](int i) { return m_data[i]; } const T_00fce270& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fce270* begin() { return m_data; }
  void pushBack(const T_00fce270& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fce270)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mk_00fce270 { u32* d; u32 y; int n; }; extern "C" void fn_00fce0c8(void* t, u32 k, u32 v);
void f_00fce270(void* t, const Mk_00fce270& m) { const int n = m.n; for (int i = 0; i <= n; i++) { if (m.d[i] != 0xffffffff) fn_00fce0c8(t, m.d[n + 1 + i], m.d[(n + 1) * 2 + i]); } }
// as ._Z10f_00fce270PvRK11Mk_00fce270 00fce270
