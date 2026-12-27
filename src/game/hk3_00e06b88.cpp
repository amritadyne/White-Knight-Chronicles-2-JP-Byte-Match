// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e06b88 { char m_bool; hkBool_00e06b88() {} hkBool_00e06b88(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e06b88 { int m_finishing; };
struct hkThreadMemory_00e06b88 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e06b88* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e06b88 { hkBaseObject_00e06b88() {} virtual ~hkBaseObject_00e06b88() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e06b88 : hkBaseObject_00e06b88 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e06b88() : m_referenceCount(1) {} 
    hkReferencedObject_00e06b88(hkFinishLoadedObjectFlag_00e06b88) {}
    virtual ~hkReferencedObject_00e06b88() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e06b88* b = static_cast<hkReferencedObject_00e06b88*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e06b88* b = static_cast<hkReferencedObject_00e06b88*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e06b88> struct hkArray_00e06b88 { T_00e06b88* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e06b88() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e06b88(hkFinishLoadedObjectFlag_00e06b88) {}
  ~hkArray_00e06b88() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e06b88), 24); }
  T_00e06b88& operator[](int i) { return m_data[i]; } const T_00e06b88& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e06b88* begin() { return m_data; }
  void pushBack(const T_00e06b88& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e06b88)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ag_00e06b88 { u32 z[3]; int m_12; u32 y; int m_20; u32 x[13]; int m_76; u32 s1() const { return m_20 * 4 + 8; } u32 s2() const { return m_76 * 128 + 160; } }; struct WC_00e06b88 { u32 z[10]; hkArray_00e06b88<Ag_00e06b88*> m_40; int g(); };
static inline int mx(int a, int b) { return a < b ? b : a; }
int WC_00e06b88::g() { int r = 0; for (int i = m_40.getSize() - 1; i >= 0; i--) { const Ag_00e06b88* a = m_40[i]; const int s = a->m_12 + a->s1() + a->s2(); if (r < s) r = s; } return r; }
// as ._ZN11WC_00e06b881gEv 00e06b88
