// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d36d30 { char m_bool; hkBool_00d36d30() {} hkBool_00d36d30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d36d30 { int m_finishing; };
struct hkThreadMemory_00d36d30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d36d30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d36d30 { hkBaseObject_00d36d30() { }  hkBaseObject_00d36d30(int) {} virtual ~hkBaseObject_00d36d30() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d36d30 : hkBaseObject_00d36d30 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d36d30() : m_referenceCount(1) {} 
    hkReferencedObject_00d36d30(hkFinishLoadedObjectFlag_00d36d30) {}
    virtual ~hkReferencedObject_00d36d30() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d36d30* b = static_cast<hkReferencedObject_00d36d30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d36d30* b = static_cast<hkReferencedObject_00d36d30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d36d30> struct hkArray_00d36d30 { T_00d36d30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d36d30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d36d30(hkFinishLoadedObjectFlag_00d36d30) {}
  ~hkArray_00d36d30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d36d30), 24); }
  T_00d36d30& operator[](int i) { return m_data[i]; } const T_00d36d30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d36d30* begin() { return m_data; }
  void pushBack(const T_00d36d30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d36d30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d36d30 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Nl_00d36d30 { Nl_00d36d30* nx; u32 z[3]; hkV_00d36d30 v; }; struct Ls_00d36d30 { Nl_00d36d30* f; int n; }; struct Pl_00d36d30 { u32 z[5]; Ls_00d36d30 m_20; u32 y[10]; hkArray_00d36d30<hkV_00d36d30> m_68; }; struct Va_00d36d30 { hkV_00d36d30* d; int n; int c; Va_00d36d30() : d(0), n(0), c(0x80000000) {} ~Va_00d36d30() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * 16, 24); } void rr(int k_, int s) __asm__("fn_00c86700"); hkV_00d36d30* bg() { return d; } void ss(int k) { if ((c & 0x3fffffff) < k) rr(k, 16); n = k; } }; extern "C" void fn_00d739d8(const Va_00d36d30& v, hkArray_00d36d30<hkV_00d36d30>& o); extern "C" void fn_00d73d20(hkArray_00d36d30<hkV_00d36d30>& o, const void* a, void* b); struct HS_00d36d30 { u32 z[2]; Pl_00d36d30* m_8; void p(const void* a, void* b); };
void HS_00d36d30::p(const void* a, void* b) { hkArray_00d36d30<hkV_00d36d30>& pl = m_8->m_68; if (pl.m_size == 0) { const Ls_00d36d30& l = m_8->m_20; Va_00d36d30 v; const int n = l.n; if (n > 0) v.rr(n, 16); v.n = n; hkV_00d36d30* b = v.d; hkV_00d36d30* q = b; for (const Nl_00d36d30* p = l.f; p; p = p->nx) *q++ = p->v; fn_00d739d8(v, pl); } fn_00d73d20(pl, a, b); }
// as ._ZN11HS_00d36d301pEPKvPv 00d36d30
