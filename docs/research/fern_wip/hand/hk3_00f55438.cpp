// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f55438 { char m_bool; hkBool_00f55438() {} hkBool_00f55438(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f55438 { int m_finishing; };
struct hkThreadMemory_00f55438 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f55438* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f55438 { hkBaseObject_00f55438() { }  hkBaseObject_00f55438(int) {} virtual ~hkBaseObject_00f55438() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f55438 : hkBaseObject_00f55438 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f55438() : m_referenceCount(1) {} hkReferencedObject_00f55438(const hkReferencedObject_00f55438&) { m_referenceCount = 1; }
    hkReferencedObject_00f55438(hkFinishLoadedObjectFlag_00f55438) {}
    virtual ~hkReferencedObject_00f55438() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f55438* b = static_cast<hkReferencedObject_00f55438*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f55438* b = static_cast<hkReferencedObject_00f55438*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f55438> struct hkArray_00f55438 { T_00f55438* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f55438() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f55438(hkFinishLoadedObjectFlag_00f55438) {}
  ~hkArray_00f55438() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f55438), 24); }
  T_00f55438& operator[](int i) { return m_data[i]; } const T_00f55438& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f55438* begin() { return m_data; }
  void pushBack(const T_00f55438& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f55438)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wc_00f55438 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual int n() const; }; struct Vh_00f55438 { u32 z[15]; Wc_00f55438* m_60; }; struct E80_00f55438 { u32 z[20]; }; struct E48_00f55438 { u32 z[12]; }; struct Ou_00f55438 { void* m_0; E80_00f55438* m_4; E80_00f55438* m_8; E48_00f55438* m_12; }; struct BM_00f55438 { u32 z[2]; hkArray_00f55438<Vh_00f55438*> m_8; u16 m_20; void g(void* p, int, Ou_00f55438& o) const; };
void BM_00f55438::g(void* p, int, Ou_00f55438& o) const { int c = 0; for (int i = 0; i < m_8.getSize(); i++) c += m_8[i]->m_60->n(); char* b = (char*)p; E80_00f55438* a = (E80_00f55438*)(b + m_20 * sizeof(E80_00f55438)); o.m_0 = p; o.m_4 = a; o.m_8 = a + c; o.m_12 = (E48_00f55438*)o.m_8 + c; }
// as ._ZNK11BM_00f554381gEPviR11Ou_00f55438 00f55438
