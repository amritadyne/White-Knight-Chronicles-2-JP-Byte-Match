// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fdd00c { char m_bool; hkBool_00fdd00c() {} hkBool_00fdd00c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fdd00c { int m_finishing; };
struct hkThreadMemory_00fdd00c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fdd00c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fdd00c { hkBaseObject_00fdd00c() { }  hkBaseObject_00fdd00c(int) {} virtual ~hkBaseObject_00fdd00c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00fdd00c : hkBaseObject_00fdd00c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00fdd00c() : m_referenceCount(1) {} 
    hkReferencedObject_00fdd00c(hkFinishLoadedObjectFlag_00fdd00c) {}
    virtual ~hkReferencedObject_00fdd00c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fdd00c* b = static_cast<hkReferencedObject_00fdd00c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fdd00c* b = static_cast<hkReferencedObject_00fdd00c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fdd00c> struct hkArray_00fdd00c { T_00fdd00c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fdd00c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fdd00c(hkFinishLoadedObjectFlag_00fdd00c) {}
  ~hkArray_00fdd00c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fdd00c), 24); }
  T_00fdd00c& operator[](int i) { return m_data[i]; } const T_00fdd00c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fdd00c* begin() { return m_data; }
  void pushBack(const T_00fdd00c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fdd00c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00fdd00c { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00fdd00c* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00fdd00c { const char* n; u32 t; u32 w; }; struct E4_00fdd00c { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00fdd00c* s = tms; if (s->m_48 > s->m_16) { E3_00fdd00c* e = (E3_00fdd00c*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00fdd00c* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00fdd00c* e = (E4_00fdd00c*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00fdd00c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Fa_00fdd00c { virtual void a(); u32 z; }; struct Fb_00fdd00c { virtual void b(); }; struct Fc_00fdd00c { virtual void c(); }; struct Fd_00fdd00c { virtual void d(); }; struct Fe_00fdd00c { virtual void e(); }; struct Fl_00fdd00c : Fa_00fdd00c, Fb_00fdd00c, Fc_00fdd00c, Fd_00fdd00c, Fe_00fdd00c { }; struct In_00fdd00c { hkV_00fdd00c m_0, m_16; hkBool_00fdd00c m_32; }; struct RC_00fdd00c; struct Ci_00fdd00c { hkV_00fdd00c m_0; int m_16; const hkV_00fdd00c* m_20; int m_24; const void* m_28; }; struct Bp_00fdd00c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual void o17(); virtual void o18(); virtual void o19(); virtual void o20(); virtual void o21(); virtual void o22(); virtual void o23(); virtual void rc(const Ci_00fdd00c& i, RC_00fdd00c& c, int k) const; }; struct RC_00fdd00c { u32 a; const In_00fdd00c* m_4; const Fe_00fdd00c* m_8; void* m_12; u32 w[9]; const Fd_00fdd00c* m_f; void rc(const Bp_00fdd00c& b, const In_00fdd00c& in, const Fl_00fdd00c* f, void* c); };
void RC_00fdd00c::rc(const Bp_00fdd00c& b, const In_00fdd00c& in, const Fl_00fdd00c* f, void* c) { tm("TtRayCastSimpl"); m_12 = c; m_4 = &in; m_8 = f; if (in.m_32) m_f = f; else m_f = 0; Ci_00fdd00c i; i.m_16 = 1; i.m_24 = 16; i.m_28 = 0; i.m_0 = in.m_0; i.m_20 = &in.m_16; b.rc(i, *this, 0); tm("Et"); }
// as ._ZN11RC_00fdd00c2rcERK11Bp_00fdd00cRK11In_00fdd00cPK11Fl_00fdd00cPv 00fdd00c
