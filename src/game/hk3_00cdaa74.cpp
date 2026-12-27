// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdaa74 { char m_bool; hkBool_00cdaa74() {} hkBool_00cdaa74(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdaa74 { int m_finishing; };
struct hkThreadMemory_00cdaa74 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdaa74* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdaa74 {  virtual ~hkBaseObject_00cdaa74() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdaa74 : hkBaseObject_00cdaa74 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdaa74() { m_referenceCount = 1; } 
    hkReferencedObject_00cdaa74(hkFinishLoadedObjectFlag_00cdaa74) {}
    virtual ~hkReferencedObject_00cdaa74() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdaa74* b = static_cast<hkReferencedObject_00cdaa74*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdaa74* b = static_cast<hkReferencedObject_00cdaa74*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdaa74> struct hkArray_00cdaa74 { T_00cdaa74* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdaa74() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdaa74(hkFinishLoadedObjectFlag_00cdaa74) {}
  ~hkArray_00cdaa74() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdaa74), 24); }
  T_00cdaa74& operator[](int i) { return m_data[i]; } const T_00cdaa74& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdaa74* begin() { return m_data; }
  void pushBack(const T_00cdaa74& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdaa74)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Dt_00cdaa74 { u32 z[6]; int m_24, m_28; }; struct OI_00cdaa74 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual int fs(const char* n); virtual void* gt(int a, int b); u32 z[6]; Dt_00cdaa74* m_28; void* g(); };
void* OI_00cdaa74::g() { const int a = m_28->m_24, b = m_28->m_28; if (a >= 0 && b >= 0) return gt(a, b); return gt(fs("__data__"), 0); }
// as ._ZN11OI_00cdaa741gEv 00cdaa74
