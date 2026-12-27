// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8d5c4 { char m_bool; hkBool_00d8d5c4() {} hkBool_00d8d5c4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8d5c4 { int m_finishing; };
struct hkThreadMemory_00d8d5c4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8d5c4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8d5c4 {  virtual ~hkBaseObject_00d8d5c4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d8d5c4 : hkBaseObject_00d8d5c4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8d5c4() { m_referenceCount = 1; } 
    hkReferencedObject_00d8d5c4(hkFinishLoadedObjectFlag_00d8d5c4) {}
    virtual ~hkReferencedObject_00d8d5c4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8d5c4* b = static_cast<hkReferencedObject_00d8d5c4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8d5c4* b = static_cast<hkReferencedObject_00d8d5c4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8d5c4> struct hkArray_00d8d5c4 { T_00d8d5c4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8d5c4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8d5c4(hkFinishLoadedObjectFlag_00d8d5c4) {}
  ~hkArray_00d8d5c4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8d5c4), 24); }
  T_00d8d5c4& operator[](int i) { return m_data[i]; } const T_00d8d5c4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8d5c4* begin() { return m_data; }
  void pushBack(const T_00d8d5c4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8d5c4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00d8d5c4 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00d8d5c4* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00d8d5c4 { const char* n; u32 t; u32 w; }; struct E4_00d8d5c4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00d8d5c4* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00d8d5c4*)p)->n = n; ((E3_00d8d5c4*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00d8d5c4* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00d8d5c4* e = (E4_00d8d5c4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00d8d5c4 { V4 q; void sb(const hkV_00d8d5c4& a, const hkV_00d8d5c4& b) { q = vec_sub(a.q, b.q); } }; struct Ro2_00d8d5c4 { u32 z[8]; u32 m_32[8]; int m_64; void cl(int d) { m_64 += d; } void sk(u32 k) { m_32[m_64] = k; } }; struct In_00d8d5c4 { hkV_00d8d5c4 m_0, m_16; void* m_32; u32 m_36; }; struct Sh_00d8d5c4 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual hkBool_00d8d5c4 cr(const In_00d8d5c4& i, Ro2_00d8d5c4& o) const; }; struct Ct_00d8d5c4 { u32 z[6]; Sh_00d8d5c4* m_24; u32 y; hkV_00d8d5c4 m_32; hkBool_00d8d5c4 cr(const In_00d8d5c4& i, Ro2_00d8d5c4& o) const; }; hkBool_00d8d5c4 Ct_00d8d5c4::cr(const In_00d8d5c4& i, Ro2_00d8d5c4& o) const { tm("TtrcConvTransl"); In_00d8d5c4 q = i; q.m_0.sb(i.m_0, m_32); q.m_16.sb(i.m_16, m_32); o.cl(1); hkBool_00d8d5c4 r = m_24->cr(q, o); o.cl(-1); if (r) o.sk(0); tm("Et"); hkBool_00d8d5c4 z = r; return z; }
// as ._ZNK11Ct_00d8d5c42crERK11In_00d8d5c4R12Ro2_00d8d5c4 00d8d5c4
