// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e22f50 { char m_bool; hkBool_00e22f50() {} hkBool_00e22f50(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e22f50 { int m_finishing; };
struct hkThreadMemory_00e22f50 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e22f50* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e22f50 {  virtual ~hkBaseObject_00e22f50() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e22f50 : hkBaseObject_00e22f50 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e22f50() { m_referenceCount = 1; } 
    hkReferencedObject_00e22f50(hkFinishLoadedObjectFlag_00e22f50) {}
    virtual ~hkReferencedObject_00e22f50() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e22f50* b = static_cast<hkReferencedObject_00e22f50*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e22f50* b = static_cast<hkReferencedObject_00e22f50*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e22f50> struct hkArray_00e22f50 { T_00e22f50* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e22f50() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e22f50(hkFinishLoadedObjectFlag_00e22f50) {}
  ~hkArray_00e22f50() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e22f50), 24); }
  T_00e22f50& operator[](int i) { return m_data[i]; } const T_00e22f50& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e22f50* begin() { return m_data; }
  void pushBack(const T_00e22f50& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e22f50)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e22f50 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e22f50* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e22f50 { const char* n; u32 t; u32 w; }; struct E4_00e22f50 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e22f50* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e22f50*)p)->n = n; ((E3_00e22f50*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e22f50* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e22f50* e = (E4_00e22f50*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Si2_00e22f50; struct Mg_00e22f50 { u32 z; int m_4; }; extern Mg_00e22f50* g_01557290; struct Wo_00e22f50 { u32 z[93]; int m_372; }; struct Pf_00e22f50 { float v; u32 z[3]; }; struct St_00e22f50 { Pf_00e22f50 a, b, d, i; }; extern "C" { void fn_00e138a8(Wo_00e22f50*, int, int); void fn_00e37fe0(Wo_00e22f50*, const St_00e22f50&); } enum Rs { R0, R1, R2, R3, R4 = 0x7fffffff, R5 = 0xffffffff }; struct Si_00e22f50 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual Rs co(const St_00e22f50& s); u16 m_4, m_6; u32 m_8; Wo_00e22f50* m_12; u8 m_16; float m_20, m_24, m_28; u32 z[2]; Rs m_40; Rs st(); Rs f2(); }; static inline void ss(St_00e22f50& s, float a, float b) { s.a.v = a; s.b.v = b; s.d.v = b - a; s.i.v = s.d.v != 0.0f ? 1.0f / s.d.v : 0.0f; }
Rs Si_00e22f50::st() { fn_00e138a8(m_12, 0, 1); St_00e22f50 s; if (m_40 == 3) ss(s, m_20, m_24); else ss(s, m_24, m_24 + m_28); co(s); if (g_01557290->m_4 == 1) { tm("Et"); return m_40; } if (m_40 == 2) { m_24 += m_28; Wo_00e22f50* w = m_12; if (w->m_372) { tm("TtPostCollideCB"); fn_00e37fe0(m_12, s); tm("Et"); } m_16 = 1; } m_40 = R0; return R0; }
// as ._ZN11Si_00e22f502stEv 00e22f50
