// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dcd02c { char m_bool; hkBool_00dcd02c() {} hkBool_00dcd02c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dcd02c { int m_finishing; };
struct hkThreadMemory_00dcd02c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dcd02c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dcd02c { hkBaseObject_00dcd02c() {} virtual ~hkBaseObject_00dcd02c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dcd02c : hkBaseObject_00dcd02c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dcd02c() { m_referenceCount = 1; } 
    hkReferencedObject_00dcd02c(hkFinishLoadedObjectFlag_00dcd02c) {}
    virtual ~hkReferencedObject_00dcd02c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dcd02c* b = static_cast<hkReferencedObject_00dcd02c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dcd02c* b = static_cast<hkReferencedObject_00dcd02c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dcd02c> struct hkArray_00dcd02c { T_00dcd02c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dcd02c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dcd02c(hkFinishLoadedObjectFlag_00dcd02c) {}
  ~hkArray_00dcd02c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dcd02c), 24); }
  T_00dcd02c& operator[](int i) { return m_data[i]; } const T_00dcd02c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dcd02c* begin() { return m_data; }
  void pushBack(const T_00dcd02c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dcd02c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00dcd02c { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dcd02c* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dcd02c { const char* n; u32 t; u32 w; }; struct E4_00dcd02c { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dcd02c* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00dcd02c*)p)->n = n; ((E3_00dcd02c*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00dcd02c* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dcd02c* e = (E4_00dcd02c*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00dcd02c { V4 q; void sn(const hkV_00dcd02c& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Sh_00dcd02c { u32 z[3]; int m_12; const Sh_00dcd02c* m_16; u32 y; const Sh_00dcd02c* m_24; }; struct Cd_00dcd02c { const Sh_00dcd02c* m_0; u32 m_4; const void* m_8; const Cd_00dcd02c* m_12; Cd_00dcd02c(const Cd_00dcd02c* p, const void* t) { m_8 = t; m_12 = p; } void ss(const Sh_00dcd02c* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dcd02c; struct BC_00dcd02c { virtual ~BC_00dcd02c() {} hkBool_00dcd02c m_4; BC_00dcd02c() : m_4(false) {} virtual void b1(); }; struct FC_00dcd02c : BC_00dcd02c {  virtual void b1(); }; struct SF_00dcd02c : BC_00dcd02c { BC_00dcd02c& m_8; SF_00dcd02c(BC_00dcd02c& o) : m_8(o) {}  virtual void b1(); }; struct PC_00dcd02c { virtual ~PC_00dcd02c() {} float m_4; PC_00dcd02c() { m_4 = 3.40282e+38f; } virtual void b1(); }; struct SP_00dcd02c : PC_00dcd02c { PC_00dcd02c& m_8; SP_00dcd02c(PC_00dcd02c& o) : m_8(o) {}  virtual void b1(); }; struct Cp_00dcd02c { hkV_00dcd02c p, n; }; struct CC_00dcd02c : PC_00dcd02c { hkBool_00dcd02c m_8; Cp_00dcd02c m_16; u32 w[4]; CC_00dcd02c() {  }  virtual void b1(); }; typedef void* (*Fp0)(const Cd_00dcd02c& a, const Cd_00dcd02c& b, const In_00dcd02c& i, void* m); typedef void (*Fp1)(const Cd_00dcd02c& a, const Cd_00dcd02c& b, const In_00dcd02c& i, BC_00dcd02c& o); typedef void (*Fp2)(const Cd_00dcd02c& a, const Cd_00dcd02c& b, const In_00dcd02c& i, PC_00dcd02c& o); typedef void (*Fp3)(const Cd_00dcd02c& a, const Cd_00dcd02c& b, const In_00dcd02c& i, PC_00dcd02c& o, PC_00dcd02c* s); struct Fe_00dcd02c { Fp0 f0; Fp1 f1; Fp2 f2; Fp3 f3; void* f4; }; struct Di_00dcd02c { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dcd02c m_2464[4]; const Fe_00dcd02c& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Pd_00dcd02c { const Di_00dcd02c* v; const Di_00dcd02c* operator->() const { return v; } const Di_00dcd02c& operator*() const { return *v; } operator const Di_00dcd02c*() const { return v; } }; struct In_00dcd02c { Pd_00dcd02c m_0; u32 z[19]; u32 m_80; }; 
void f_00dcd02c(const Cd_00dcd02c& a, const Cd_00dcd02c& b, const In_00dcd02c& i, PC_00dcd02c& o) { tl("LthkpBvAgent", "StcheckBvShape"); { const Sh_00dcd02c* s = a.m_0; Cd_00dcd02c c(&a, a.m_8); c.ss(s->m_16, (u32)-1); const int t = b.m_0->m_12; Fp1 fn = (*i.m_0).ge(c.m_0->m_12, t).f1; FC_00dcd02c f; fn(c, b, i, f); if (f.m_4) { tm("Stchild"); c.ss(s->m_24, 0); (*i.m_0).ge(c.m_0->m_12, t).f2(c, b, i, o); } } tm("Et"); }
// as ._Z10f_00dcd02cRK11Cd_00dcd02cS1_RK11In_00dcd02cR11PC_00dcd02c 00dcd02c
