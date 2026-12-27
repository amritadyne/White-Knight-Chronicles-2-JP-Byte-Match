// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Sh { u32 z[3]; int m_12; const Sh* m_16; u32 y; const Sh* m_24; }; struct Cd { const Sh* m_0; u32 m_4; const void* m_8; const Cd* m_12; Cd(const Cd* p, const void* t) { m_8 = t; m_12 = p; } void ss(const Sh* s, u32 k) { m_0 = s; m_4 = k; } }; struct In; struct BC { virtual ~BC() {} hkBool m_4; BC() : m_4(false) {} virtual void b1(); }; struct FC : BC { virtual ~FC() {} virtual void b1(); }; struct SF : BC { BC& m_8; SF(BC& o) : m_8(o) {}  virtual void b1(); }; struct PC { virtual ~PC() {} float m_4; PC() { m_4 = 3.40282e+38f; } virtual void b1(); }; struct SP : PC { PC& m_8; SP(PC& o) : m_8(o) {}  virtual void b1(); }; struct Cp { hkV p, n; }; struct CC : PC { hkBool m_8; Cp m_16; CC() {  }  virtual void b1(); }; struct Mg; typedef struct Ag* (*Fp0)(const Cd& a, const Cd& b, const In& i, Mg* m); typedef void (*Fp1)(const Cd& a, const Cd& b, const In& i, BC& o); typedef void (*Fp2)(const Cd& a, const Cd& b, const In& i, PC& o); typedef void (*Fp3)(const Cd& a, const Cd& b, const In& i, PC& o, PC* s); struct Fe { Fp0 f0; Fp1 f1; Fp2 f2; Fp3 f3; void* f4; }; struct Di { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe m_2464[4]; int nt(int a, int b, u32 k) const { return k ? m_1440[a][b] : m_416[a][b]; } int nt(int a, int b, const In& i) const; struct Ag* ne(const Cd& a, const Cd& b, const In& i, Mg* m) const; }; struct Pd { const Di* v; const Di* operator->() const { return v; } const Di& operator*() const { return *v; } }; struct In { Pd m_0; u32 z[19]; u32 m_80; }; struct Ag : hkReferencedObject { Mg* m_8; virtual void gp(const Cd& a, const Cd& b, const In& i, BC& o); virtual void gc(const Cd& a, const Cd& b, const In& i, PC& o); virtual void lc(const Cd& a, const Cd& b, const In& i, PC& o, PC* s); }; struct Ap { Ag* v; Ag* operator->() const { return v; } bool operator!() const { return !v; } void operator=(Ag* p) { v = p; } }; struct BA : Ag { void q(const Cd& a, const Cd& b, const In& i, PC& o); Ag* m_12; Ag* m_16; void m(const Cd& a, const Cd& b, const In& i, PC& o); }; inline int Di::nt(int a, int b, const In& i) const { if (i.m_80) return m_1440[a][b]; else return m_416[a][b]; } inline Ag* Di::ne(const Cd& a, const Cd& b, const In& i, Mg* m) const { return m_2464[nt(a.m_0->m_12, b.m_0->m_12, i.m_80)].f0(a, b, i, m); } static inline Ag* gn(const In& i, const Cd& a, const Cd& b, Mg* m) { return i.m_0->ne(a, b, i, m); } static inline void sq(const BA* t_, const Cd& a, const Cd& b, const In& i, PC& o) { tl("LthkpBvAgent", "StcheckBvShape"); { const Sh* s = a.m_0; Cd c(&a, a.m_8); c.ss(s->m_16, (u32)-1); FC f; ((BA*)t_)->m_12->gp(c, b, i, f); if (f.m_4) { tm("Stchild"); c.ss(s->m_24, 0); if (!((BA*)t_)->m_16) { Mg* m = ((BA*)t_)->m_8; ((BA*)t_)->m_16 = i.m_0->ne(c, b, i, m); }  ((BA*)t_)->m_16->gc(c, b, i, o); } } tm("Et"); }
void BA::m(const Cd& b, const Cd& a, const In& i, PC& o) { SP q_(o); sq(this, a, b, i, q_); }
// as ._ZN2BA1mERK2CdS2_RK2InR2PC 00dceb28