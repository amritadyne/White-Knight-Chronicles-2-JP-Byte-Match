// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dcfe10 { char m_bool; hkBool_00dcfe10() {} hkBool_00dcfe10(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dcfe10 { int m_finishing; };
struct hkThreadMemory_00dcfe10 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dcfe10* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dcfe10 {  virtual ~hkBaseObject_00dcfe10() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dcfe10 : hkBaseObject_00dcfe10 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dcfe10() { m_referenceCount = 1; } 
    hkReferencedObject_00dcfe10(hkFinishLoadedObjectFlag_00dcfe10) {}
    virtual ~hkReferencedObject_00dcfe10() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dcfe10* b = static_cast<hkReferencedObject_00dcfe10*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dcfe10* b = static_cast<hkReferencedObject_00dcfe10*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dcfe10> struct hkArray_00dcfe10 { T_00dcfe10* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dcfe10() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dcfe10(hkFinishLoadedObjectFlag_00dcfe10) {}
  ~hkArray_00dcfe10() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dcfe10), 24); }
  T_00dcfe10& operator[](int i) { return m_data[i]; } const T_00dcfe10& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dcfe10* begin() { return m_data; }
  void pushBack(const T_00dcfe10& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dcfe10)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Ty { T0, T29 = 29, T64 = 64 }; struct Ph_00dcfe10 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void rm(void* a, void* b); }; struct PA_00dcfe10 { virtual ~PA_00dcfe10(); u32 z[2]; void* m_12; void* m_16; Ph_00dcfe10* m_20; Ph_00dcfe10* m_24; int m_28, m_32; void c(); };
void PA_00dcfe10::c() { if (m_28 == 29) m_20->rm(m_12, m_16); if (m_32 == 29) m_24->rm(m_16, m_12); delete this; }
// as ._ZN11PA_00dcfe101cEv 00dcfe10
