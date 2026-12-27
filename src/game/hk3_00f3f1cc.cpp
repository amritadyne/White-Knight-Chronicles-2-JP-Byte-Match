// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3f1cc { char m_bool; hkBool_00f3f1cc() {} hkBool_00f3f1cc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3f1cc { int m_finishing; };
struct hkThreadMemory_00f3f1cc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3f1cc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3f1cc {  virtual ~hkBaseObject_00f3f1cc() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f3f1cc : hkBaseObject_00f3f1cc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f3f1cc() : m_referenceCount(1) {} 
    hkReferencedObject_00f3f1cc(hkFinishLoadedObjectFlag_00f3f1cc) {}
    virtual ~hkReferencedObject_00f3f1cc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3f1cc* b = static_cast<hkReferencedObject_00f3f1cc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3f1cc* b = static_cast<hkReferencedObject_00f3f1cc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3f1cc> struct hkArray_00f3f1cc { T_00f3f1cc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3f1cc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3f1cc(hkFinishLoadedObjectFlag_00f3f1cc) {}
  ~hkArray_00f3f1cc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3f1cc), 24); }
  T_00f3f1cc& operator[](int i) { return m_data[i]; } const T_00f3f1cc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3f1cc* begin() { return m_data; }
  void pushBack(const T_00f3f1cc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3f1cc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fl_00f3f1cc { u8 v; void o(int k) { v |= k; } bool g(int k) const { return v & k; } }; struct PJ_00f3f1cc : hkReferencedObject_00f3f1cc { u32 z; Fl_00f3f1cc m_12; virtual void x(); void r(); };
void PJ_00f3f1cc::r() { if ((m_12.v & 1) == 0) { x(); m_12.o(1); } }
// as ._ZN11PJ_00f3f1cc1rEv 00f3f1cc
