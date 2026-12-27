// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f55540 { char m_bool; hkBool_00f55540() {} hkBool_00f55540(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f55540 { int m_finishing; };
struct hkThreadMemory_00f55540 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f55540* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f55540 { hkBaseObject_00f55540() {} virtual ~hkBaseObject_00f55540() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f55540 : hkBaseObject_00f55540 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f55540() : m_referenceCount(1) {} 
    hkReferencedObject_00f55540(hkFinishLoadedObjectFlag_00f55540) {}
    virtual ~hkReferencedObject_00f55540() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f55540* b = static_cast<hkReferencedObject_00f55540*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f55540* b = static_cast<hkReferencedObject_00f55540*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f55540> struct hkArray_00f55540 { T_00f55540* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f55540() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f55540(hkFinishLoadedObjectFlag_00f55540) {}
  ~hkArray_00f55540() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f55540), 24); }
  T_00f55540& operator[](int i) { return m_data[i]; } const T_00f55540& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f55540* begin() { return m_data; }
  void pushBack(const T_00f55540& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f55540)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wc_00f55540 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual int n() const; }; struct Vh_00f55540 { u32 z[15]; Wc_00f55540* m_60; }; struct BM_00f55540 { u32 z[2]; hkArray_00f55540<Vh_00f55540*> m_8; u16 m_20; int g(int p) const; };
int BM_00f55540::g(int p) const { int c = 0; for (int i = 0; i < m_8.getSize(); i++) c += m_8[i]->m_60->n(); const int& b = c * 48; const int a = c * 80; const int d = m_20 * 80; const u32 e = p * 16; return (d + a) + (e + b); }
// as ._ZNK11BM_00f555401gEi 00f55540
