// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdc5f8 { char m_bool; hkBool_00cdc5f8() {} hkBool_00cdc5f8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdc5f8 { int m_finishing; };
struct hkThreadMemory_00cdc5f8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdc5f8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdc5f8 {  virtual ~hkBaseObject_00cdc5f8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdc5f8 : hkBaseObject_00cdc5f8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdc5f8() { m_referenceCount = 1; } 
    hkReferencedObject_00cdc5f8(hkFinishLoadedObjectFlag_00cdc5f8) {}
    virtual ~hkReferencedObject_00cdc5f8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdc5f8* b = static_cast<hkReferencedObject_00cdc5f8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdc5f8* b = static_cast<hkReferencedObject_00cdc5f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdc5f8> struct hkArray_00cdc5f8 { T_00cdc5f8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdc5f8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdc5f8(hkFinishLoadedObjectFlag_00cdc5f8) {}
  ~hkArray_00cdc5f8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdc5f8), 24); }
  T_00cdc5f8& operator[](int i) { return m_data[i]; } const T_00cdc5f8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdc5f8* begin() { return m_data; }
  void pushBack(const T_00cdc5f8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdc5f8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fr_00cdc5f8 { void* h; int n; }; struct Mm_00cdc5f8 { u32 z[9]; int m_36; Fr_00cdc5f8 r[17]; void sl(int k, void* p, int c) __asm__("fn_00c8e590"); void fr(int k, void* p, int c) { if (r[k].n < m_36) { Fr_00cdc5f8& f = r[k]; f.n++; *(void**)p = f.h; f.h = p; } else sl(k, p, c); } }; struct Rr_00cdc5f8 { void rr() __asm__("fn_00c922e8"); }; struct Dv_00cdc5f8 { virtual ~Dv_00cdc5f8(); }; template<class T_00cdc5f8> struct Rp_00cdc5f8 { T_00cdc5f8* p; ~Rp_00cdc5f8() { if (p) p->rr(); p = 0; } }; struct P8_00cdc5f8 { u32 a, b; }; struct Va_00cdc5f8 { P8_00cdc5f8* d; int n; int c; ~Va_00cdc5f8() { if (c >= 0) TM->deallocateChunk(d, c * 8, 24); } void operator delete(void* p) { ((Mm_00cdc5f8*)TM)->fr(1, p, 24); } }; struct PR_00cdc5f8 : hkReferencedObject_00cdc5f8 { u32 z[4]; virtual ~PR_00cdc5f8() __asm__("fn_00cda800"); }; struct BR_00cdc5f8 : PR_00cdc5f8 { Rr_00cdc5f8* m_24; u32 y[2]; hkArray_00cdc5f8<void*> m_36; u32 x[17]; Va_00cdc5f8* m_116; Dv_00cdc5f8* m_120; Rp_00cdc5f8<Rr_00cdc5f8> m_124; virtual ~BR_00cdc5f8(); void operator delete(void* p) { hkReferencedObject_00cdc5f8* b = static_cast<hkReferencedObject_00cdc5f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 6); } };
BR_00cdc5f8::~BR_00cdc5f8() { delete m_120; delete m_116; m_24->rr(); }
// as ._ZN11BR_00cdc5f8D0Ev 00cdc5f8
