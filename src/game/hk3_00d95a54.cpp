// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d95a54 { char m_bool; hkBool_00d95a54() {} hkBool_00d95a54(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d95a54 { int m_finishing; };
struct hkThreadMemory_00d95a54 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d95a54* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d95a54 { hkBaseObject_00d95a54() {} virtual ~hkBaseObject_00d95a54() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d95a54 : hkBaseObject_00d95a54 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d95a54() { m_referenceCount = 1; } hkReferencedObject_00d95a54(const hkReferencedObject_00d95a54&) { m_referenceCount = 1; }
    hkReferencedObject_00d95a54(hkFinishLoadedObjectFlag_00d95a54) {}
    virtual ~hkReferencedObject_00d95a54() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d95a54* b = static_cast<hkReferencedObject_00d95a54*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d95a54* b = static_cast<hkReferencedObject_00d95a54*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d95a54> struct hkArray_00d95a54 { T_00d95a54* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d95a54() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d95a54(hkFinishLoadedObjectFlag_00d95a54) {}
  ~hkArray_00d95a54() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d95a54), 24); }
  T_00d95a54& operator[](int i) { return m_data[i]; } const T_00d95a54& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d95a54* begin() { return m_data; }
  void pushBack(const T_00d95a54& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d95a54)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ts_00d95a54 { u32 z[4]; u32 y[4]; const void* m_32; u32 m_36; const void* m_40; u32 m_44; int m_48; u32 m_52;  }; extern u32 g_01557280[]; struct Ar_00d95a54 { Ts_00d95a54* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); }; struct Fm_00d95a54 { u32 z[13]; Ar_00d95a54 m_52; }; 
void f_00d95a54(Fm_00d95a54* m, const Ts_00d95a54& p) { Ar_00d95a54& a = m->m_52; if (a.n == (a.c & 0x3fffffff)) a.rs(sizeof(Ts_00d95a54)); Ts_00d95a54& t = a.d[a.n]; a.n++; t = p; if ((int)t.m_32 == 0) { t.m_48 = 1; t.m_40 = g_01557280; t.m_32 = g_01557280; } }
// as ._Z10f_00d95a54P11Fm_00d95a54RK11Ts_00d95a54 00d95a54
