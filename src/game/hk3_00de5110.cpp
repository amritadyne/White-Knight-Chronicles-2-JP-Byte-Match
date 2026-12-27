// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de5110 { char m_bool; hkBool_00de5110() {} hkBool_00de5110(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de5110 { int m_finishing; };
struct hkThreadMemory_00de5110 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de5110* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de5110 {  virtual ~hkBaseObject_00de5110() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de5110 : hkBaseObject_00de5110 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de5110() { m_referenceCount = 1; } 
    hkReferencedObject_00de5110(hkFinishLoadedObjectFlag_00de5110) {}
    virtual ~hkReferencedObject_00de5110() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de5110* b = static_cast<hkReferencedObject_00de5110*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de5110* b = static_cast<hkReferencedObject_00de5110*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de5110> struct hkArray_00de5110 { T_00de5110* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de5110() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de5110(hkFinishLoadedObjectFlag_00de5110) {}
  ~hkArray_00de5110() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de5110), 24); }
  T_00de5110& operator[](int i) { return m_data[i]; } const T_00de5110& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de5110* begin() { return m_data; }
  void pushBack(const T_00de5110& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de5110)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00de5110; struct Ca_00de5110 { Sh_00de5110** d; int n; int c; void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (k > o) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 4); } } }; struct Sh_00de5110 { u32 z[4]; float m_16; void ar() __asm__("fn_00c91ca4"); }; struct CL_00de5110 { u32 z[4]; float m_16; u32 y[12]; Ca_00de5110 m_68; void s(Sh_00de5110** s, int n); };
void CL_00de5110::s(Sh_00de5110** s, int n) { Ca_00de5110& a = m_68; a.rv(n); a.n = n; m_16 = s[0]->m_16; for (int i = 0; i < n; i++) { a.d[i] = s[i]; s[i]->ar(); } }
// as ._ZN11CL_00de51101sEPP11Sh_00de5110i 00de5110
