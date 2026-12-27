// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dcd28c { char m_bool; hkBool_00dcd28c() {} hkBool_00dcd28c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dcd28c { int m_finishing; };
struct hkThreadMemory_00dcd28c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dcd28c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dcd28c { hkBaseObject_00dcd28c() {} virtual ~hkBaseObject_00dcd28c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dcd28c : hkBaseObject_00dcd28c {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dcd28c() { m_referenceCount = 1; } hkReferencedObject_00dcd28c(const hkReferencedObject_00dcd28c&) { m_referenceCount = 1; }
    hkReferencedObject_00dcd28c(hkFinishLoadedObjectFlag_00dcd28c) {}
    virtual ~hkReferencedObject_00dcd28c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dcd28c* b = static_cast<hkReferencedObject_00dcd28c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dcd28c* b = static_cast<hkReferencedObject_00dcd28c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dcd28c> struct hkArray_00dcd28c { T_00dcd28c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dcd28c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dcd28c(hkFinishLoadedObjectFlag_00dcd28c) {}
  ~hkArray_00dcd28c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dcd28c), 24); }
  T_00dcd28c& operator[](int i) { return m_data[i]; } const T_00dcd28c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dcd28c* begin() { return m_data; }
  void pushBack(const T_00dcd28c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dcd28c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00dcd28c { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dcd28c* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dcd28c { const char* n; u32 t; u32 w; }; struct E4_00dcd28c { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dcd28c* s = tms; if (s->m_48 > s->m_16) { E3_00dcd28c* e = (E3_00dcd28c*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00dcd28c* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dcd28c* e = (E4_00dcd28c*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00dcd28c { V4 q; void sn(const hkV_00dcd28c& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Sh_00dcd28c { u32 z[3]; int m_12; const Sh_00dcd28c* m_16; u32 y; const Sh_00dcd28c* m_24; }; struct Cd_00dcd28c { const Sh_00dcd28c* m_0; u32 m_4; const void* m_8; const Cd_00dcd28c* m_12; Cd_00dcd28c(const Cd_00dcd28c* p, const void* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dcd28c* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dcd28c; struct BC_00dcd28c { virtual ~BC_00dcd28c() {} hkBool_00dcd28c m_4; BC_00dcd28c() : m_4(false) {} virtual void b1(); }; struct FC_00dcd28c : BC_00dcd28c {  virtual void b1(); }; struct SF_00dcd28c : BC_00dcd28c { BC_00dcd28c& m_8; SF_00dcd28c(BC_00dcd28c& o) : m_8(o) {}  virtual void b1(); }; struct PC_00dcd28c { virtual ~PC_00dcd28c() {} float m_4; PC_00dcd28c() { m_4 = 3.40282e+38f; } virtual void b1(); }; struct SP_00dcd28c : PC_00dcd28c { PC_00dcd28c& m_8; SP_00dcd28c(PC_00dcd28c& o) : m_8(o) {}  virtual void b1(); }; struct Cp_00dcd28c { hkV_00dcd28c p, n; }; struct CC_00dcd28c : PC_00dcd28c { hkBool_00dcd28c m_8; Cp_00dcd28c m_16; CC_00dcd28c() { m_8 = false; ((float*)&m_16.n)[3] = 3.40282e+38f; m_4 = 3.40282e+38f; } virtual ~CC_00dcd28c() {} virtual void b1(); }; struct Mg_00dcd28c; typedef struct Ag_00dcd28c* (*Fp0)(const Cd_00dcd28c& a, const Cd_00dcd28c& b, const In_00dcd28c& i, Mg_00dcd28c* m); typedef void (*Fp1)(const Cd_00dcd28c& a, const Cd_00dcd28c& b, const In_00dcd28c& i, BC_00dcd28c& o); typedef void (*Fp2)(const Cd_00dcd28c& a, const Cd_00dcd28c& b, const In_00dcd28c& i, PC_00dcd28c& o); typedef void (*Fp3)(const Cd_00dcd28c& a, const Cd_00dcd28c& b, const In_00dcd28c& i, PC_00dcd28c& o, PC_00dcd28c* s); struct Fe_00dcd28c { Fp0 f0; Fp1 f1; Fp2 f2; Fp3 f3; void* f4; }; struct Di_00dcd28c { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dcd28c m_2464[4]; const Fe_00dcd28c& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Pd_00dcd28c { const Di_00dcd28c* v; const Di_00dcd28c* operator->() const { return v; } const Di_00dcd28c& operator*() const { return *v; } }; struct In_00dcd28c { Pd_00dcd28c m_0; u32 z[19]; u32 m_80; }; 
void f_00dcd28c(const Cd_00dcd28c& a, const Cd_00dcd28c& b, const In_00dcd28c& i, PC_00dcd28c& o, PC_00dcd28c* e) { tl("LthkpBvAgent", "StcheckBvShape"); { const Sh_00dcd28c* s = a.m_0; Cd_00dcd28c c(&a, a.m_8); c.ss(s->m_16, (u32)-1); const int t = b.m_0->m_12; Fp3 fn = i.m_0->ge(c.m_0->m_12, t).f3; CC_00dcd28c f; fn(c, b, i, f, &f); if (f.m_8) { tm("Stchild"); c.ss(s->m_24, 0); (*i.m_0).ge(c.m_0->m_12, t).f3(c, b, i, o, e); } } tm("Et"); }
// as ._Z10f_00dcd28cRK11Cd_00dcd28cS1_RK11In_00dcd28cR11PC_00dcd28cPS5_ 00dcd28c
