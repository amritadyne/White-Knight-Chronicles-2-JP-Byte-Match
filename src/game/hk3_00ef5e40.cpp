// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ef5e40 { char m_bool; hkBool_00ef5e40() {} hkBool_00ef5e40(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ef5e40 { int m_finishing; };
struct hkThreadMemory_00ef5e40 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ef5e40* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ef5e40 {  virtual ~hkBaseObject_00ef5e40() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ef5e40 : hkBaseObject_00ef5e40 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ef5e40() { m_referenceCount = 1; } 
    hkReferencedObject_00ef5e40(hkFinishLoadedObjectFlag_00ef5e40) {}
    virtual ~hkReferencedObject_00ef5e40() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ef5e40* b = static_cast<hkReferencedObject_00ef5e40*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ef5e40* b = static_cast<hkReferencedObject_00ef5e40*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ef5e40> struct hkArray_00ef5e40 { T_00ef5e40* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ef5e40() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ef5e40(hkFinishLoadedObjectFlag_00ef5e40) {}
  ~hkArray_00ef5e40() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ef5e40), 24); }
  T_00ef5e40& operator[](int i) { return m_data[i]; } const T_00ef5e40& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ef5e40* begin() { return m_data; }
  void pushBack(const T_00ef5e40& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ef5e40)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct St_00ef5e40; struct Qu_00ef5e40; struct L_00ef5e40 { virtual void o0(); virtual void o1(); virtual void x(const St_00ef5e40& p, Qu_00ef5e40& q); }; struct CP_00ef5e40 { u32 z[32]; hkArray_00ef5e40<L_00ef5e40*> m_128; void f(const St_00ef5e40& p, Qu_00ef5e40& q); };
void CP_00ef5e40::f(const St_00ef5e40& p, Qu_00ef5e40& q) { hkArray_00ef5e40<L_00ef5e40*>& a = m_128; for (int i = a.getSize() - 1; i >= 0; i--) a[i]->x(p, q); }
// as ._ZN11CP_00ef5e401fERK11St_00ef5e40R11Qu_00ef5e40 00ef5e40
