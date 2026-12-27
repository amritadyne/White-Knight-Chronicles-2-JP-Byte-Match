// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e073ec { char m_bool; hkBool_00e073ec() {} hkBool_00e073ec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e073ec { int m_finishing; };
struct hkThreadMemory_00e073ec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e073ec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e073ec {  virtual ~hkBaseObject_00e073ec() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e073ec : hkBaseObject_00e073ec {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e073ec() { m_referenceCount = 1; } 
    hkReferencedObject_00e073ec(hkFinishLoadedObjectFlag_00e073ec) {}
    virtual ~hkReferencedObject_00e073ec() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e073ec* b = static_cast<hkReferencedObject_00e073ec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e073ec* b = static_cast<hkReferencedObject_00e073ec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e073ec> struct hkArray_00e073ec { T_00e073ec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e073ec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e073ec(hkFinishLoadedObjectFlag_00e073ec) {}
  ~hkArray_00e073ec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e073ec), 24); }
  T_00e073ec& operator[](int i) { return m_data[i]; } const T_00e073ec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e073ec* begin() { return m_data; }
  void pushBack(const T_00e073ec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e073ec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e073ec { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e073ec* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e073ec { const char* n; u32 t; u32 w; }; struct E4_00e073ec { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e073ec* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e073ec*)p)->n = n; ((E3_00e073ec*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e073ec* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e073ec* e = (E4_00e073ec*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } extern const float g_0141e160[]; struct Fa_00e073ec { u32 z[2]; }; struct Fb_00e073ec { u32 z; }; struct Fc_00e073ec : Fa_00e073ec, Fb_00e073ec { }; struct Wx_00e073ec { u32 z[62]; void* m_248; }; struct Mx_00e073ec { u32 z[6]; hkBool_00e073ec m_24; void c(const void* a, const void* b, const Fb_00e073ec* f, Wx_00e073ec* w, void* x, void* y, void* v) const __asm__("._ZNK11LC_00e4e2641cEPvS0_S0_S0_S0_S0_S0_"); }; struct Bc_00e073ec { virtual ~Bc_00e073ec() {} virtual void b0(); }; struct Lc_00e073ec : Bc_00e073ec { u32 z[47]; float m_192; Lc_00e073ec() : m_192(g_0141e160[6]) {} virtual ~Lc_00e073ec() {} virtual void b1(); void c(void* b, const void* p, const void* q, const Fb_00e073ec* f, Wx_00e073ec* w, void* x, void* k, void* y, void* v) __asm__("fn_01056c94"); }; struct Wc_00e073ec { u32 z[21]; void* m_84; Mx_00e073ec* m_88; u32 y[6]; Wx_00e073ec* m_116; Fc_00e073ec* m_120; void lc(const void* a, const void* b, void* x, void* y); }; void Wc_00e073ec::lc(const void* a, const void* b, void* x, void* y) { tm("TtworldLinCast"); if (m_88 && !m_88->m_24) { m_88->c(a, b, m_120, m_116, m_116->m_248, x, y); } else { Lc_00e073ec c; c.c(m_84, a, b, m_120, m_116, m_116->m_248, 0, x, y); } tm("Et"); }
// as ._ZN11Wc_00e073ec2lcEPKvS1_PvS2_ 00e073ec
