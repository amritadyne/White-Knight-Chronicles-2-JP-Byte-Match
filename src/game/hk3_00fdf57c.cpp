// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fdf57c { char m_bool; hkBool_00fdf57c() {} hkBool_00fdf57c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fdf57c { int m_finishing; };
struct hkThreadMemory_00fdf57c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fdf57c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fdf57c {  virtual ~hkBaseObject_00fdf57c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fdf57c : hkBaseObject_00fdf57c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fdf57c() { m_referenceCount = 1; } 
    hkReferencedObject_00fdf57c(hkFinishLoadedObjectFlag_00fdf57c) {}
    virtual ~hkReferencedObject_00fdf57c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fdf57c* b = static_cast<hkReferencedObject_00fdf57c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fdf57c* b = static_cast<hkReferencedObject_00fdf57c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fdf57c> struct hkArray_00fdf57c { T_00fdf57c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fdf57c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fdf57c(hkFinishLoadedObjectFlag_00fdf57c) {}
  ~hkArray_00fdf57c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fdf57c), 24); }
  T_00fdf57c& operator[](int i) { return m_data[i]; } const T_00fdf57c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fdf57c* begin() { return m_data; }
  void pushBack(const T_00fdf57c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fdf57c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct V_00fdf57c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual int x(); }; struct It_00fdf57c { u8 z[17]; hkBool_00fdf57c m_17; }; struct El_00fdf57c { It_00fdf57c* m_0; u32 y[3]; }; struct SB_00fdf57c { u8 z[2]; u8 m_2; u8 w; u32 y[5]; V_00fdf57c* m_24; u32 x[3]; El_00fdf57c* p; int n; void c(); };
void SB_00fdf57c::c() { if (m_24->x()) { m_2 = 2; return; } for (int i = 0; i < n; i++) { if (p[i].m_0->m_17) { m_2 = 2; return; } } m_2 = 1; }
// as ._ZN11SB_00fdf57c1cEv 00fdf57c
