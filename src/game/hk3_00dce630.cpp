// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dce630 { char m_bool; hkBool_00dce630() {} hkBool_00dce630(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dce630 { int m_finishing; };
struct hkThreadMemory_00dce630 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dce630* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dce630 { hkBaseObject_00dce630() { }  hkBaseObject_00dce630(int) {} virtual ~hkBaseObject_00dce630() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dce630 : hkBaseObject_00dce630 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dce630() : m_referenceCount(1) {} 
    hkReferencedObject_00dce630(hkFinishLoadedObjectFlag_00dce630) {}
    virtual ~hkReferencedObject_00dce630() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dce630* b = static_cast<hkReferencedObject_00dce630*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dce630* b = static_cast<hkReferencedObject_00dce630*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dce630> struct hkArray_00dce630 { T_00dce630* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dce630() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dce630(hkFinishLoadedObjectFlag_00dce630) {}
  ~hkArray_00dce630() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dce630), 24); }
  T_00dce630& operator[](int i) { return m_data[i]; } const T_00dce630& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dce630* begin() { return m_data; }
  void pushBack(const T_00dce630& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dce630)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00dce630 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dce630* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dce630 { const char* n; u32 t; u32 w; }; struct E4_00dce630 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dce630* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00dce630*)p)->n = n; ((E3_00dce630*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00dce630* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dce630* e = (E4_00dce630*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00dce630 { V4 q; void sn(const hkV_00dce630& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Sh_00dce630 { u32 z[3]; int m_12; const Sh_00dce630* m_16; u32 y; const Sh_00dce630* m_24; }; struct Cd_00dce630 { const Sh_00dce630* m_0; u32 m_4; const void* m_8; const Cd_00dce630* m_12; Cd_00dce630(const Cd_00dce630* p, const void* t) { m_8 = t; m_12 = p; } void ss(const Sh_00dce630* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dce630; struct BC_00dce630 { virtual ~BC_00dce630() {} hkBool_00dce630 m_4; BC_00dce630() : m_4(false) {} virtual void b1(); }; struct FC_00dce630 : BC_00dce630 {  virtual void b1(); }; struct SF_00dce630 : BC_00dce630 { BC_00dce630& m_8; SF_00dce630(BC_00dce630& o) : m_8(o) {}  virtual void b1(); }; struct PC_00dce630 { virtual ~PC_00dce630() {} float m_4; PC_00dce630() { m_4 = 3.40282e+38f; } virtual void b1(); }; struct SP_00dce630 : PC_00dce630 { PC_00dce630& m_8; SP_00dce630(PC_00dce630& o) : m_8(o) {}  virtual void b1(); }; struct Cp_00dce630 { hkV_00dce630 p, n; }; struct CC_00dce630 : PC_00dce630 { hkBool_00dce630 m_8; Cp_00dce630 m_16; u32 w[4]; CC_00dce630() {  }  virtual void b1(); }; struct Mg_00dce630; typedef struct Ag_00dce630* (*Fp0)(const Cd_00dce630& a, const Cd_00dce630& b, const In_00dce630& i, Mg_00dce630* m); typedef void (*Fp1)(const Cd_00dce630& a, const Cd_00dce630& b, const In_00dce630& i, BC_00dce630& o); typedef void (*Fp2)(const Cd_00dce630& a, const Cd_00dce630& b, const In_00dce630& i, PC_00dce630& o); typedef void (*Fp3)(const Cd_00dce630& a, const Cd_00dce630& b, const In_00dce630& i, PC_00dce630& o, PC_00dce630* s); struct Fe_00dce630 { Fp0 f0; Fp1 f1; Fp2 f2; Fp3 f3; void* f4; }; struct Di_00dce630 { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dce630 m_2464[4]; const Fe_00dce630& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Pd_00dce630 { const Di_00dce630* v; const Di_00dce630* operator->() const { return v; } const Di_00dce630& operator*() const { return *v; } }; struct In_00dce630 { Pd_00dce630 m_0; u32 z[19]; u32 m_80; }; 
void f_00dce630(const Cd_00dce630& b, const Cd_00dce630& a, const In_00dce630& i, BC_00dce630& o) { SF_00dce630 q(o); tl("LthkpBvAgent", "StcheckBvShape"); { const Sh_00dce630* s = a.m_0; Cd_00dce630 c(&a, a.m_8); c.ss(s->m_16, (u32)-1); const int t = b.m_0->m_12; Fp1 fn = (*i.m_0).ge(c.m_0->m_12, t).f1; FC_00dce630 f; fn(c, b, i, f); if (f.m_4) { tm("Stchild"); c.ss(s->m_24, 0); i.m_0->ge(c.m_0->m_12, t).f1(c, b, i, q); } } tm("lt"); }
// as ._Z10f_00dce630RK11Cd_00dce630S1_RK11In_00dce630R11BC_00dce630 00dce630
