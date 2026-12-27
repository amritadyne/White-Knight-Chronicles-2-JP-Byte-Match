// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d80ef0 { char m_bool; hkBool_00d80ef0() {} hkBool_00d80ef0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d80ef0 { int m_finishing; };
struct hkThreadMemory_00d80ef0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d80ef0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d80ef0 { hkBaseObject_00d80ef0() { }  hkBaseObject_00d80ef0(int) {} virtual ~hkBaseObject_00d80ef0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d80ef0 : hkBaseObject_00d80ef0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d80ef0() : m_referenceCount(1) {} 
    hkReferencedObject_00d80ef0(hkFinishLoadedObjectFlag_00d80ef0) {}
    virtual ~hkReferencedObject_00d80ef0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d80ef0* b = static_cast<hkReferencedObject_00d80ef0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d80ef0* b = static_cast<hkReferencedObject_00d80ef0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d80ef0> struct hkArray_00d80ef0 { T_00d80ef0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d80ef0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d80ef0(hkFinishLoadedObjectFlag_00d80ef0) {}
  ~hkArray_00d80ef0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d80ef0), 24); }
  T_00d80ef0& operator[](int i) { return m_data[i]; } const T_00d80ef0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d80ef0* begin() { return m_data; }
  void pushBack(const T_00d80ef0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d80ef0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00d80ef0 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00d80ef0* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00d80ef0 { const char* n; u32 t; u32 w; }; struct E4_00d80ef0 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00d80ef0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00d80ef0*)p)->n = n; ((E3_00d80ef0*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00d80ef0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00d80ef0* e = (E4_00d80ef0*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00d80ef0 { V4 q; void sn(const hkV_00d80ef0& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Ab_00d80ef0 { hkV_00d80ef0 m_0, m_16; void se() { m_0.q = spl(3.40282e+38f); m_16.q = spl(-3.40282e+38f); } }; static inline void vmn(hkV_00d80ef0& o, const hkV_00d80ef0& a, const hkV_00d80ef0& b) { o.q = vec_min(a.q, b.q); } static inline void vmx(hkV_00d80ef0& o, const hkV_00d80ef0& a, const hkV_00d80ef0& b) { o.q = vec_max(a.q, b.q); } struct Tf_00d80ef0; struct Sh_00d80ef0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void ga(const Tf_00d80ef0& t, float f, Ab_00d80ef0& o) const; }; struct Ct_00d80ef0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual u32 fk() const; virtual u32 nk(u32 k) const; virtual void a5(); virtual const Sh_00d80ef0* cs(u32 k, void* b) const; }; struct S0_00d80ef0 { virtual void s0(); u32 z[3]; }; struct Sc_00d80ef0 : S0_00d80ef0, Ct_00d80ef0 { void ga(const Tf_00d80ef0& t, float f, Ab_00d80ef0& o) const; };
void Sc_00d80ef0::ga(const Tf_00d80ef0& t, float f, Ab_00d80ef0& o) const { tm("TthkpShapeCollection::getAabb"); o.se(); __attribute__((aligned(16))) char bf[256];  for (u32 k = fk(); k != 0xffffffff; k = nk(k)) { const Sh_00d80ef0* s = cs(k, bf); Ab_00d80ef0 a; s->ga(t, f, a); { V4 y = a.m_0.q; hkV_00d80ef0& x = o.m_0; x.q = vec_min(x.q, y); } { hkV_00d80ef0& x = o.m_16; x.q = vec_max(x.q, a.m_16.q); } } tm("Et"); }
// as ._ZNK11Sc_00d80ef02gaERK11Tf_00d80ef0fR11Ab_00d80ef0 00d80ef0
