// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbce9c_00dbce9c { char m_bool; hkBool_00dbce9c_00dbce9c() {} hkBool_00dbce9c_00dbce9c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbce9c_00dbce9c { int m_finishing; };
struct hkThreadMemory_00dbce9c_00dbce9c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbce9c_00dbce9c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbce9c_00dbce9c {  virtual ~hkBaseObject_00dbce9c_00dbce9c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbce9c_00dbce9c : hkBaseObject_00dbce9c_00dbce9c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dbce9c_00dbce9c() { m_referenceCount = 1; } 
    hkReferencedObject_00dbce9c_00dbce9c(hkFinishLoadedObjectFlag_00dbce9c_00dbce9c) {}
    virtual ~hkReferencedObject_00dbce9c_00dbce9c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbce9c_00dbce9c* b = static_cast<hkReferencedObject_00dbce9c_00dbce9c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbce9c_00dbce9c* b = static_cast<hkReferencedObject_00dbce9c_00dbce9c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbce9c_00dbce9c> struct hkArray_00dbce9c_00dbce9c { T_00dbce9c_00dbce9c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbce9c_00dbce9c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbce9c_00dbce9c(hkFinishLoadedObjectFlag_00dbce9c_00dbce9c) {}
  ~hkArray_00dbce9c_00dbce9c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbce9c_00dbce9c), 24); }
  T_00dbce9c_00dbce9c& operator[](int i) { return m_data[i]; } const T_00dbce9c_00dbce9c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbce9c_00dbce9c* begin() { return m_data; }
  void pushBack(const T_00dbce9c_00dbce9c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbce9c_00dbce9c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00dbce9c_00dbce9c; struct Tr_00dbce9c_00dbce9c { V4 a[4]; }; struct Cd_00dbce9c_00dbce9c { const Sh_00dbce9c_00dbce9c* m_0; u32 m_4; const Tr_00dbce9c_00dbce9c* m_8; u32 m_12; }; struct Mg_00dbce9c_00dbce9c; struct In_00dbce9c_00dbce9c; enum Ty { T0, T1, T2, T3 }; struct Fa_00dbce9c_00dbce9c { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual Ty ge(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i); }; struct In_00dbce9c_00dbce9c { u32 m_0; u32 z[15]; Fa_00dbce9c_00dbce9c* m_64; }; struct Tf_00dbce9c_00dbce9c { Tr_00dbce9c_00dbce9c t; Tf_00dbce9c_00dbce9c(const Tr_00dbce9c_00dbce9c& a, const Tr_00dbce9c_00dbce9c& b) { su(a, b); } void su(const Tr_00dbce9c_00dbce9c& a, const Tr_00dbce9c_00dbce9c& b) __asm__("fn_00c89c3c"); }; struct Ca_00dbce9c_00dbce9c { u32 z[3]; float a; u32 z1[4]; float b; u32 z2[5]; void in(const Sh_00dbce9c_00dbce9c* a, const Sh_00dbce9c_00dbce9c* b, const Tf_00dbce9c_00dbce9c& t) __asm__("fn_00eaff00"); }; struct Ag_00dbce9c_00dbce9c : hkReferencedObject_00dbce9c_00dbce9c { void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbce9c_00dbce9c* p = (hkReferencedObject_00dbce9c_00dbce9c*)TM->allocateChunk(n, 32); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {}  }; struct SA_00dbce9c_00dbce9c : Ag_00dbce9c_00dbce9c { u32 z[12]; SA_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m) __asm__("fn_00db4e78"); }; struct SX_00dbce9c_00dbce9c : SA_00dbce9c_00dbce9c { virtual void q0(); SX_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m) : SA_00dbce9c_00dbce9c(a, b, i, m) {} }; struct SB_00dbce9c_00dbce9c : SX_00dbce9c_00dbce9c { virtual void q0(); SB_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m) : SX_00dbce9c_00dbce9c(a, b, i, m) {} }; struct GA_00dbce9c_00dbce9c : Ag_00dbce9c_00dbce9c { u32 m_8; Ca_00dbce9c_00dbce9c m_12; u32 y[12]; GA_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, Mg_00dbce9c_00dbce9c* m) __asm__("fn_00de8fbc"); }; struct GP_00dbce9c_00dbce9c : GA_00dbce9c_00dbce9c { u32 w[3]; virtual void q0(); GP_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, Mg_00dbce9c_00dbce9c* m) : GA_00dbce9c_00dbce9c(a, b, m) {} }; struct G0_00dbce9c_00dbce9c : GA_00dbce9c_00dbce9c { virtual void q0(); G0_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, Mg_00dbce9c_00dbce9c* m) : GA_00dbce9c_00dbce9c(a, b, m) {} }; struct GM_00dbce9c_00dbce9c : G0_00dbce9c_00dbce9c { u32 m_116; hkBool_00dbce9c_00dbce9c m_120; u8 m_121; u32 w; virtual void q0(); void ini(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const Sh_00dbce9c_00dbce9c* s, const Sh_00dbce9c_00dbce9c* q) { Tf_00dbce9c_00dbce9c r(*a.m_8, *b.m_8); m_12.in(s, q, r); } GM_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m, Ty t) : G0_00dbce9c_00dbce9c(a, b, m) { m_116 = i.m_0; m_120 = true; m_121 = t; ini(a, b, a.m_0, b.m_0);  } };
struct GN_00dbce9c_00dbce9c : GM_00dbce9c_00dbce9c { virtual void q0(); GN_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m, Ty t) : GM_00dbce9c_00dbce9c(a, b, i, m, t) {} };
struct GL_00dbce9c_00dbce9c : GN_00dbce9c_00dbce9c { virtual void q0(); GL_00dbce9c_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m, Ty t) : GN_00dbce9c_00dbce9c(a, b, i, m, t) { m_12.b = -1.0f; m_12.a = -1.0f; } };
Ag_00dbce9c_00dbce9c* f_00dbce9c(const Cd_00dbce9c_00dbce9c& a, const Cd_00dbce9c_00dbce9c& b, const In_00dbce9c_00dbce9c& i, Mg_00dbce9c_00dbce9c* m) { if (!m) return new SA_00dbce9c_00dbce9c(a, b, i, m); const Ty t = i.m_64->ge(a, b, i); switch (t) { case T1: return new SA_00dbce9c_00dbce9c(a, b, i, m); case T2: return new GP_00dbce9c_00dbce9c(a, b, m); case T0: return new GL_00dbce9c_00dbce9c(b, a, i, m, t); default: return 0; } }
// as ._Z10f_00dbce9cRK20Cd_00dbce9c_00dbce9cS1_RK20In_00dbce9c_00dbce9cP20Mg_00dbce9c_00dbce9c 00dbce9c
