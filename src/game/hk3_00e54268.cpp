// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e54268 { char m_bool; hkBool_00e54268() {} hkBool_00e54268(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e54268 { int m_finishing; };
struct hkThreadMemory_00e54268 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e54268* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e54268 { hkBaseObject_00e54268() { }  hkBaseObject_00e54268(int) {} virtual ~hkBaseObject_00e54268() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0_00e54268 : hkBaseObject_00e54268 { virtual ~hkReferencedObject_L0_00e54268() {} }; struct hkReferencedObject_L1_00e54268 : hkReferencedObject_L0_00e54268 { virtual ~hkReferencedObject_L1_00e54268() {} }; struct hkReferencedObject_00e54268 : hkReferencedObject_L1_00e54268 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e54268() : m_referenceCount(1) {} 
    hkReferencedObject_00e54268(hkFinishLoadedObjectFlag_00e54268) {}
    virtual ~hkReferencedObject_00e54268() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e54268* b = static_cast<hkReferencedObject_00e54268*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e54268* b = static_cast<hkReferencedObject_00e54268*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e54268> struct hkArray_00e54268 { T_00e54268* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e54268() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e54268(hkFinishLoadedObjectFlag_00e54268) {}
  ~hkArray_00e54268() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e54268), 24); }
  T_00e54268& operator[](int i) { return m_data[i]; } const T_00e54268& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e54268* begin() { return m_data; }
  void pushBack(const T_00e54268& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e54268)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Bo_00e54268 { u8 z[42]; signed char m_42; }; struct Cd_00e54268 { u8 z[16]; signed char m_16; Bo_00e54268* ow() const { return (Bo_00e54268*)((char*)this + m_16); } }; struct Qp_00e54268 { u32 a, b; u16 p; u16 q[3]; }; struct Qu_00e54268 { u64 a[6]; Qp_00e54268 m_48; u32 y[4]; }; struct Di_00e54268 { u8 z[6832]; signed char m_q[12][10]; u8 y[8]; Qu_00e54268 m_u[8]; int gq(const Bo_00e54268* a, const Bo_00e54268* b) const { return m_q[a->m_42][b->m_42]; } u16 pr(int q) const { return ((const Qp_00e54268&)m_u[q].m_48).p; } }; struct Wo_00e54268 { u32 z[31]; const Di_00e54268* m_124; }; struct Ci_00e54268 : hkReferencedObject_00e54268 { u32 m_8; void* m_12; u32 m_16; Bo_00e54268* m_20; Bo_00e54268* m_24; u32 z[6]; Ci_00e54268(int k) __asm__("fn_00dea0f0"); virtual ~Ci_00e54268(); void sp(int p) __asm__("fn_00dea300"); }; struct GC_00e54268 : hkReferencedObject_00e54268 { u32 z[10]; GC_00e54268(Ci_00e54268* c, Bo_00e54268* a, Bo_00e54268* b) __asm__("fn_00e64d50"); virtual ~GC_00e54268(); }; struct Cb_00e54268 : hkReferencedObject_00e54268 { int m_8; Cb_00e54268(int k) : m_8(k) {} }; struct CM_00e54268 : Cb_00e54268 { Wo_00e54268* m_12; u16 m_16, m_18; GC_00e54268 m_20; Ci_00e54268 m_68; int m_120; u32 m_124; CM_00e54268(Wo_00e54268* w, Bo_00e54268* a, Bo_00e54268* b) : Cb_00e54268(0), m_20(&m_68, a, b), m_68(1) { m_68.m_12 = &m_20; m_68.m_20 = a; m_68.m_24 = b; m_12 = w; m_18 = 0; m_16 = 0; m_20.m_memSizeAndFlags = 0; m_68.m_memSizeAndFlags = 0; m_120 = -1; const Di_00e54268* d = w->m_124; m_68.sp(d->pr(d->gq(a, b))); } virtual ~CM_00e54268(); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e54268* b = (hkReferencedObject_00e54268*)TM->allocateChunk(n, 35); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Fa_00e54268 : hkReferencedObject_00e54268 { Wo_00e54268* m_8; CM_00e54268* cr(Cd_00e54268* a, Cd_00e54268* b); };
CM_00e54268* Fa_00e54268::cr(Cd_00e54268* ca, Cd_00e54268* cb) { Bo_00e54268* a = ca->ow(); Bo_00e54268* b = cb->ow(); CM_00e54268* m = new CM_00e54268(m_8, a, b); return m; }
// as ._ZN11Fa_00e542682crEP11Cd_00e54268S1_ 00e54268
