// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
/* creates the GSK collision agent for two convex shapes; sister of 00dbd188 */
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbd414 { char m_bool; hkBool_00dbd414() {} hkBool_00dbd414(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbd414 { int m_finishing; };
struct hkThreadMemory_00dbd414 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbd414* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbd414 {  virtual ~hkBaseObject_00dbd414() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbd414 : hkBaseObject_00dbd414 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dbd414() { m_referenceCount = 1; } 
    hkReferencedObject_00dbd414(hkFinishLoadedObjectFlag_00dbd414) {}
    virtual ~hkReferencedObject_00dbd414() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbd414* b = static_cast<hkReferencedObject_00dbd414*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbd414* b = static_cast<hkReferencedObject_00dbd414*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbd414> struct hkArray_00dbd414 { T_00dbd414* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbd414() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbd414(hkFinishLoadedObjectFlag_00dbd414) {}
  ~hkArray_00dbd414() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbd414), 24); }
  T_00dbd414& operator[](int i) { return m_data[i]; } const T_00dbd414& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbd414* begin() { return m_data; }
  void pushBack(const T_00dbd414& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbd414)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00dbd414; struct Tr_00dbd414 { V4 a[4]; }; struct Cd_00dbd414 { const Sh_00dbd414* m_0; u32 m_4; const Tr_00dbd414* m_8; u32 m_12; }; struct Mg_00dbd414; struct In_00dbd414; enum Ty { T0, T1, T2, T3 }; struct Fa_00dbd414 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual Ty ge(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i); }; struct In_00dbd414 { u32 m_0; u32 z[15]; struct RP { Fa_00dbd414* p; Fa_00dbd414* operator->() const { return p; } } m_64; }; struct Tf_00dbd414 { Tr_00dbd414 t; Tf_00dbd414(const Tr_00dbd414& a, const Tr_00dbd414& b) { su(a, b); } void su(const Tr_00dbd414& a, const Tr_00dbd414& b) __asm__("fn_00c89c3c"); }; struct Ca_00dbd414 { u32 z[3]; float a; u32 z1[4]; float b; u32 z2[5]; void in(const Sh_00dbd414* a, const Sh_00dbd414* b, const Tf_00dbd414& t) __asm__("fn_00eaff00"); }; struct Ag_00dbd414 : hkReferencedObject_00dbd414 { void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbd414* p = (hkReferencedObject_00dbd414*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SA_00dbd414 : Ag_00dbd414 { u32 z[12]; SA_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m) __asm__("fn_00db51d0"); }; struct SY_00dbd414 : Ag_00dbd414 { u32 z[12]; SY_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m) __asm__("fn_00db4e78"); }; struct SX_00dbd414 : SA_00dbd414 { virtual void q0(); SX_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m) : SA_00dbd414(a, b, i, m) {} }; struct SB_00dbd414 : SX_00dbd414 { virtual void q0(); SB_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m) : SX_00dbd414(a, b, i, m) {} }; struct GA_00dbd414 : Ag_00dbd414 { u32 m_8; Ca_00dbd414 m_12; u32 y[12]; GA_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, Mg_00dbd414* m) __asm__("fn_00de8fbc"); }; struct GP_00dbd414 : GA_00dbd414 { u32 w[3]; virtual void q0(); GP_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, Mg_00dbd414* m) : GA_00dbd414(a, b, m) {} }; struct G0_00dbd414 : GA_00dbd414 { virtual void q0(); G0_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, Mg_00dbd414* m) : GA_00dbd414(a, b, m) {} }; struct GL_00dbd414 : G0_00dbd414 { u32 m_116; hkBool_00dbd414 m_120; u8 m_121; u32 w; virtual void q0(); void ini(const Cd_00dbd414& a, const Cd_00dbd414& b, const Sh_00dbd414* s, const Sh_00dbd414* q) { Tf_00dbd414 r(*a.m_8, *b.m_8); m_12.in(s, q, r); } GL_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m, Ty t) : G0_00dbd414(a, b, m) { m_116 = i.m_0; m_120 = true; m_121 = t; ini(a, b, a.m_0, b.m_0); } };
struct GN_00dbd414 : GL_00dbd414 { virtual void q0(); GN_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m, Ty t) : GL_00dbd414(a, b, i, m, t) { } };
struct GS_00dbd414 : GN_00dbd414 { virtual void q0(); GS_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m, Ty t) : GN_00dbd414(a, b, i, m, t) { m_12.b = -1.0f; m_12.a = -1.0f; } };

Ag_00dbd414* f_00dbd414(const Cd_00dbd414& a, const Cd_00dbd414& b, const In_00dbd414& i, Mg_00dbd414* m) { if (!m) return new SY_00dbd414(a, b, i, m); Ty t = i.m_64->ge(a, b, i); switch (t) { case T1: return new SY_00dbd414(a, b, i, m); case T2: t = i.m_64->ge(b, a, i); switch (t) { case T1: return new SB_00dbd414(b, a, i, m); case T2: return new GP_00dbd414(a, b, m); case T0: { GL_00dbd414* const p = new GL_00dbd414(a, b, i, m, t); p->m_12.b = -1.0f; p->m_12.a = -1.0f; return p; } default: return 0; } case T0: return new GS_00dbd414(b, a, i, m, t); default: return 0; } }
// as ._Z10f_00dbd414RK11Cd_00dbd414S1_RK11In_00dbd414P11Mg_00dbd414 00dbd414
