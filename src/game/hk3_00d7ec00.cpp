// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7ec00 { char m_bool; hkBool_00d7ec00() {} hkBool_00d7ec00(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7ec00 { int m_finishing; };
struct hkThreadMemory_00d7ec00 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7ec00* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7ec00 { hkBaseObject_00d7ec00() {} virtual ~hkBaseObject_00d7ec00() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d7ec00 : hkBaseObject_00d7ec00 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d7ec00() { m_referenceCount = 1; } hkReferencedObject_00d7ec00(const hkReferencedObject_00d7ec00&) { m_referenceCount = 1; }
    hkReferencedObject_00d7ec00(hkFinishLoadedObjectFlag_00d7ec00) {}
    virtual ~hkReferencedObject_00d7ec00() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7ec00* b = static_cast<hkReferencedObject_00d7ec00*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7ec00* b = static_cast<hkReferencedObject_00d7ec00*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7ec00> struct hkArray_00d7ec00 { T_00d7ec00* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7ec00() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7ec00(hkFinishLoadedObjectFlag_00d7ec00) {}
  ~hkArray_00d7ec00() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7ec00), 24); }
  T_00d7ec00& operator[](int i) { return m_data[i]; } const T_00d7ec00& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7ec00* begin() { return m_data; }
  void pushBack(const T_00d7ec00& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7ec00)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00d7ec00 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00d7ec00* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00d7ec00 { const char* n; u32 t; u32 w; }; struct E4_00d7ec00 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00d7ec00* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00d7ec00*)p)->n = n; ((E3_00d7ec00*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00d7ec00* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00d7ec00* e = (E4_00d7ec00*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00d7ec00 { V4 q; }; struct Fa_00d7ec00 { u32 z[4]; }; struct Fb_00d7ec00 { u32 z; }; struct Fc_00d7ec00 { u32 z; }; struct Fl_00d7ec00 : Fa_00d7ec00, Fb_00d7ec00, Fc_00d7ec00 { }; struct In_00d7ec00 { hkV_00d7ec00 m_0; u32 y[4]; hkBool_00d7ec00 m_32; }; struct Ri_00d7ec00 { hkV_00d7ec00 m_0; void* m_16; const void* m_20; int m_24; const void* m_28; }; struct Rc_00d7ec00; struct Bp_00d7ec00 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void s16(); virtual void s17(); virtual void s18(); virtual void s19(); virtual void s20(); virtual void s21(); virtual void s22(); virtual void s23(); virtual void cr(const Ri_00d7ec00& r, Rc_00d7ec00* c, int k); }; struct Rc_00d7ec00 { u32 z; In_00d7ec00* m_4; Fc_00d7ec00* m_8; const void* m_12; void* m_16; u32 y[12]; Fb_00d7ec00* m_68; void cr(Bp_00d7ec00* b, In_00d7ec00* i, void* n, Fl_00d7ec00* f, void* e, const void* s, void* c); }; void Rc_00d7ec00::cr(Bp_00d7ec00* b, In_00d7ec00* i, void* n, Fl_00d7ec00* f, void* e, const void* s, void* c) { tm("TtRayCastFSP"); m_4 = i; m_8 = f; m_12 = s; m_16 = c; if (i->m_32) m_68 = f; else m_68 = 0; { Ri_00d7ec00 r; r.m_28 = e; r.m_16 = n; r.m_24 = 48; r.m_0 = i->m_0; r.m_20 = (char*)i + 16; b->cr(r, this, 0); } tm("Et"); }
// as ._ZN11Rc_00d7ec002crEP11Bp_00d7ec00P11In_00d7ec00PvP11Fl_00d7ec00S4_PKvS4_ 00d7ec00
