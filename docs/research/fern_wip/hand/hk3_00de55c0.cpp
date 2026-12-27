// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de55c0 { char m_bool; hkBool_00de55c0() {} hkBool_00de55c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de55c0 { int m_finishing; };
struct hkThreadMemory_00de55c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de55c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de55c0 {  virtual ~hkBaseObject_00de55c0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de55c0 : hkBaseObject_00de55c0 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00de55c0() : m_referenceCount(1) {} hkReferencedObject_00de55c0(const hkReferencedObject_00de55c0&) { m_referenceCount = 1; }
    hkReferencedObject_00de55c0(hkFinishLoadedObjectFlag_00de55c0) {}
    virtual ~hkReferencedObject_00de55c0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de55c0* b = static_cast<hkReferencedObject_00de55c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de55c0* b = static_cast<hkReferencedObject_00de55c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de55c0> struct hkArray_00de55c0 { T_00de55c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de55c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de55c0(hkFinishLoadedObjectFlag_00de55c0) {}
  ~hkArray_00de55c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de55c0), 24); }
  T_00de55c0& operator[](int i) { return m_data[i]; } const T_00de55c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de55c0* begin() { return m_data; }
  void pushBack(const T_00de55c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de55c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00de55c0 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00de55c0* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00de55c0 { const char* n; u32 t; u32 w; }; struct E4_00de55c0 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00de55c0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00de55c0*)p)->n = n; ((E3_00de55c0*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00de55c0* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00de55c0* e = (E4_00de55c0*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Ri_00de55c0; struct Ro_00de55c0 { u32 z[8]; u32 m_32[8]; int m_64; void ch() { ++m_64; } }; struct Sh_00de55c0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual hkBool_00de55c0 rc(const Ri_00de55c0& i, Ro_00de55c0& o) const; }; struct Cl_00de55c0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void a17(); virtual void a18(); virtual void a19(); virtual u32 fk() const; virtual u32 nk(u32 k) const; virtual void a22(); virtual const Sh_00de55c0* cs(u32 k, char* b) const; hkBool_00de55c0 rc(const Ri_00de55c0& i, Ro_00de55c0& o) const; };
hkBool_00de55c0 Cl_00de55c0::rc(const Ri_00de55c0& i, Ro_00de55c0& o) const { tm("TtrcCxList"); o.m_64++; u32 bk = 0xffffffff; for (u32 k = fk(); k != 0xffffffff; k = nk(k)) { __attribute__((aligned(16))) char bf[256]; const Sh_00de55c0* s = cs(k, bf); hkBool_00de55c0 h = s->rc(i, o); if (h) bk = k; } o.m_64--; bool r = false; if (bk != 0xffffffff) { o.m_32[o.m_64] = bk; r = true; } tm("Et"); return r; }
// as ._ZNK11Cl_00de55c02rcERK11Ri_00de55c0R11Ro_00de55c0 00de55c0
