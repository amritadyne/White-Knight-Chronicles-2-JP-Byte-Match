// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f29ab8 { char m_bool; hkBool_00f29ab8() {} hkBool_00f29ab8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f29ab8 { int m_finishing; };
struct hkThreadMemory_00f29ab8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f29ab8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f29ab8 {  virtual ~hkBaseObject_00f29ab8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f29ab8 : hkBaseObject_00f29ab8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f29ab8() { m_referenceCount = 1; } hkReferencedObject_00f29ab8(const hkReferencedObject_00f29ab8&) { m_referenceCount = 1; }
    hkReferencedObject_00f29ab8(hkFinishLoadedObjectFlag_00f29ab8) {}
    virtual ~hkReferencedObject_00f29ab8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f29ab8* b = static_cast<hkReferencedObject_00f29ab8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f29ab8* b = static_cast<hkReferencedObject_00f29ab8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f29ab8> struct hkArray_00f29ab8 { T_00f29ab8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f29ab8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f29ab8(hkFinishLoadedObjectFlag_00f29ab8) {}
  ~hkArray_00f29ab8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f29ab8), 24); }
  T_00f29ab8& operator[](int i) { return m_data[i]; } const T_00f29ab8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f29ab8* begin() { return m_data; }
  void pushBack(const T_00f29ab8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29ab8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ch_00f29ab8 { u32 z[16]; void* m_64[4]; }; struct Bd_00f29ab8 { u32 z[6]; Ch_00f29ab8* m_24; }; struct Rf_00f29ab8 { Bd_00f29ab8* b; int i; }; struct Gr_00f29ab8 { int s, n, x; }; static inline void pb(hkArray_00f29ab8<void*>& a, void* c) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = c; } struct CF_00f29ab8 { u32 z[2]; Gr_00f29ab8* m_8; u32 y[2]; Rf_00f29ab8* m_20; void g(int a, int k, hkArray_00f29ab8<void*>& o) const; };
void CF_00f29ab8::g(int a, int k, hkArray_00f29ab8<void*>& o) const { const Gr_00f29ab8& g = m_8[a]; for (int i = 0; i < g.n; i++) { const Rf_00f29ab8& r = m_20[g.s + i]; const Ch_00f29ab8& h = r.b->m_24[r.i]; void* const c = h.m_64[k]; if (c != 0) pb(o, c); } }
// as ._ZNK11CF_00f29ab81gEiiR16hkArray_00f29ab8IPvE 00f29ab8
