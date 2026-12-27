// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ddc220 { char m_bool; hkBool_00ddc220() {} hkBool_00ddc220(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ddc220 { int m_finishing; };
struct hkThreadMemory_00ddc220 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ddc220* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ddc220 {  virtual ~hkBaseObject_00ddc220() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ddc220 : hkBaseObject_00ddc220 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ddc220() { m_referenceCount = 1; } 
    hkReferencedObject_00ddc220(hkFinishLoadedObjectFlag_00ddc220) {}
    virtual ~hkReferencedObject_00ddc220() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ddc220* b = static_cast<hkReferencedObject_00ddc220*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ddc220* b = static_cast<hkReferencedObject_00ddc220*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ddc220> struct hkArray_00ddc220 { T_00ddc220* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ddc220() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ddc220(hkFinishLoadedObjectFlag_00ddc220) {}
  ~hkArray_00ddc220() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddc220), 24); }
  T_00ddc220& operator[](int i) { return m_data[i]; } const T_00ddc220& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ddc220* begin() { return m_data; }
  void pushBack(const T_00ddc220& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ddc220)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00ddc220 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00ddc220* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00ddc220 { const char* n; u32 t; u32 w; }; struct E4_00ddc220 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00ddc220* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00ddc220*)p)->n = n; ((E3_00ddc220*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00ddc220* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00ddc220* e = (E4_00ddc220*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkV_00ddc220 { V4 q; }; struct Ro2_00ddc220 { u32 z[8]; u32 m_32[8]; int m_64; void cl(int d) { m_64 += d; } void sk(u32 k) { m_32[m_64] = k; } }; struct In_00ddc220; struct Cn_00ddc220; struct Sh_00ddc220; struct Bf_00ddc220 { V4 z[16]; }; struct Rf_00ddc220 { virtual hkBool_00ddc220 en(const In_00ddc220& i, const Sh_00ddc220& s, const Cn_00ddc220& c, u32 k) const; }; struct In_00ddc220 { hkV_00ddc220 m_0, m_16; u32 m_32; Rf_00ddc220* m_36; }; struct Sh_00ddc220 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual hkBool_00ddc220 cr(const In_00ddc220& i, Ro2_00ddc220& o) const; u32 z[3]; }; struct Cn_00ddc220 { virtual void c0(); virtual void c1(); virtual void c2(); virtual void c3(); virtual void c4(); virtual void c5(); virtual const Sh_00ddc220* gs(u32 k, Bf_00ddc220& b) const; }; struct Ms_00ddc220 : Sh_00ddc220, Cn_00ddc220 { }; struct Cp_00ddc220 : hkReferencedObject_00ddc220 { u32 z[6]; Ms_00ddc220* m_32; u32* m_36; int m_40; hkBool_00ddc220 cr(const In_00ddc220& i, Ro2_00ddc220& o) const; }; hkBool_00ddc220 Cp_00ddc220::cr(const In_00ddc220& i, Ro2_00ddc220& o) const { tm("TtrcConvxPiece"); o.cl(1); int b = -1; for (int j = 0; j < m_40; j++) { if (!i.m_36 || i.m_36->en(i, *m_32, *m_32, m_36[j])) { Bf_00ddc220 bf; const Sh_00ddc220* s = m_32->gs(m_36[j], bf); if (s->cr(i, o)) b = j; } } o.cl(-1); bool r = false; if (b != -1) { o.sk(b); r = true; } tm("Et"); return r; }
// as ._ZNK11Cp_00ddc2202crERK11In_00ddc220R12Ro2_00ddc220 00ddc220
