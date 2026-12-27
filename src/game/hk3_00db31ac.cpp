// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db31ac { char m_bool; hkBool_00db31ac() {} hkBool_00db31ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db31ac { int m_finishing; };
struct hkThreadMemory_00db31ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db31ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db31ac {  virtual ~hkBaseObject_00db31ac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db31ac : hkBaseObject_00db31ac {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db31ac() { m_referenceCount = 1; } 
    hkReferencedObject_00db31ac(hkFinishLoadedObjectFlag_00db31ac) {}
    virtual ~hkReferencedObject_00db31ac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db31ac* b = static_cast<hkReferencedObject_00db31ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db31ac* b = static_cast<hkReferencedObject_00db31ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db31ac> struct hkArray_00db31ac { T_00db31ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db31ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db31ac(hkFinishLoadedObjectFlag_00db31ac) {}
  ~hkArray_00db31ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db31ac), 24); }
  T_00db31ac& operator[](int i) { return m_data[i]; } const T_00db31ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db31ac* begin() { return m_data; }
  void pushBack(const T_00db31ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db31ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00db31ac { virtual void c(); hkBool_00db31ac m_4; Cl_00db31ac() : m_4(false) {} ~Cl_00db31ac() {} }; struct Fc_00db31ac : Cl_00db31ac { Cl_00db31ac& m_8; Fc_00db31ac(Cl_00db31ac& c) : m_8(c) {} virtual void c(); };
extern "C" void fn_00db44d8(void* a, void* b, void* c, Cl_00db31ac& d);
void f_00db31ac(void*, void* a, void* b, void* c, Cl_00db31ac& d) { Fc_00db31ac x(d); Fc_00db31ac y((Cl_00db31ac&)x); fn_00db44d8(a, b, c, y); }
// as ._Z10f_00db31acPvS_S_S_R11Cl_00db31ac 00db31ac
