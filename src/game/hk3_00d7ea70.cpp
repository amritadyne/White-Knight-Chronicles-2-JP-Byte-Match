// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7ea70 { char m_bool; hkBool_00d7ea70() {} hkBool_00d7ea70(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7ea70 { int m_finishing; };
struct hkThreadMemory_00d7ea70 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7ea70* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7ea70 {  virtual ~hkBaseObject_00d7ea70() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7ea70 : hkBaseObject_00d7ea70 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d7ea70() { m_referenceCount = 1; } 
    hkReferencedObject_00d7ea70(hkFinishLoadedObjectFlag_00d7ea70) {}
    virtual ~hkReferencedObject_00d7ea70() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7ea70* b = static_cast<hkReferencedObject_00d7ea70*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7ea70* b = static_cast<hkReferencedObject_00d7ea70*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7ea70> struct hkArray_00d7ea70 { T_00d7ea70* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7ea70() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7ea70(hkFinishLoadedObjectFlag_00d7ea70) {}
  ~hkArray_00d7ea70() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7ea70), 24); }
  T_00d7ea70& operator[](int i) { return m_data[i]; } const T_00d7ea70& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7ea70* begin() { return m_data; }
  void pushBack(const T_00d7ea70& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7ea70)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00d7ea70 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00d7ea70* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00d7ea70 { const char* n; u32 t; u32 w; }; struct E4_00d7ea70 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00d7ea70* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00d7ea70*)p)->n = n; ((E3_00d7ea70*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00d7ea70* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00d7ea70* e = (E4_00d7ea70*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00d7ea70 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Fa_00d7ea70 { virtual void a(); u32 z; }; struct Fb_00d7ea70 { virtual void b(); }; struct Fc_00d7ea70 { virtual void c(); }; struct Fd_00d7ea70 { virtual void d(); }; struct Fe_00d7ea70 { virtual void e(); }; struct Fl_00d7ea70 : Fa_00d7ea70, Fb_00d7ea70, Fc_00d7ea70, Fd_00d7ea70, Fe_00d7ea70 { }; struct In_00d7ea70 { hkV_00d7ea70 m_0, m_16; hkBool_00d7ea70 m_32; }; struct RC_00d7ea70; struct Ci_00d7ea70 { hkV_00d7ea70 m_0; int m_16; const hkV_00d7ea70* m_20; int m_24; const void* m_28; }; struct Bp_00d7ea70 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual void o17(); virtual void o18(); virtual void o19(); virtual void o20(); virtual void o21(); virtual void o22(); virtual void o23(); virtual void rc(const Ci_00d7ea70& i, RC_00d7ea70& c, int k) const; }; struct RC_00d7ea70 { u32 a; const In_00d7ea70* m_4; const Fe_00d7ea70* m_8; void* m_12; int m_16; u32 w[12]; const Fd_00d7ea70* m_f; void rc(const Bp_00d7ea70& b, const In_00d7ea70& in, const Fl_00d7ea70* f, const void* h, void* c); };
void RC_00d7ea70::rc(const Bp_00d7ea70& b, const In_00d7ea70& in, const Fl_00d7ea70* f, const void* h, void* c) { tm("TtRayCstCached"); m_12 = c; m_16 = 0; m_4 = &in; m_8 = f; if (in.m_32) m_f = f; else m_f = 0; Ci_00d7ea70 i; i.m_0 = in.m_0; i.m_16 = 1; i.m_20 = &in.m_16; i.m_24 = 16; i.m_28 = h; b.rc(i, *this, 0); tm("Et"); }
// as ._ZN11RC_00d7ea702rcERK11Bp_00d7ea70RK11In_00d7ea70PK11Fl_00d7ea70PKvPv 00d7ea70
