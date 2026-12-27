// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dcc65c { char m_bool; hkBool_00dcc65c() {} hkBool_00dcc65c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dcc65c { int m_finishing; };
struct hkThreadMemory_00dcc65c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dcc65c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dcc65c {  virtual ~hkBaseObject_00dcc65c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dcc65c : hkBaseObject_00dcc65c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dcc65c() { m_referenceCount = 1; } 
    hkReferencedObject_00dcc65c(hkFinishLoadedObjectFlag_00dcc65c) {}
    virtual ~hkReferencedObject_00dcc65c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dcc65c* b = static_cast<hkReferencedObject_00dcc65c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dcc65c* b = static_cast<hkReferencedObject_00dcc65c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dcc65c> struct hkArray_00dcc65c { T_00dcc65c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dcc65c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dcc65c(hkFinishLoadedObjectFlag_00dcc65c) {}
  ~hkArray_00dcc65c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dcc65c), 24); }
  T_00dcc65c& operator[](int i) { return m_data[i]; } const T_00dcc65c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dcc65c* begin() { return m_data; }
  void pushBack(const T_00dcc65c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dcc65c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct A_00dcc65c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void x(float a, float b, void* c); }; struct BA_00dcc65c { u32 z[3]; A_00dcc65c* m_12; A_00dcc65c* m_16; void x(float a, float b, void* c); };
void BA_00dcc65c::x(float a, float b, void* c) { m_12->x(a, b, c); if (m_16) m_16->x(a, b, c); }
// as ._ZN11BA_00dcc65c1xEffPv 00dcc65c
