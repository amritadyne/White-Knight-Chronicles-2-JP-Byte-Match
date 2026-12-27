// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ddbfe8 { char m_bool; hkBool_00ddbfe8() {} hkBool_00ddbfe8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ddbfe8 { int m_finishing; };
struct hkThreadMemory_00ddbfe8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ddbfe8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ddbfe8 {  virtual ~hkBaseObject_00ddbfe8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ddbfe8 : hkBaseObject_00ddbfe8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ddbfe8() { m_referenceCount = 1; } 
    hkReferencedObject_00ddbfe8(hkFinishLoadedObjectFlag_00ddbfe8) {}
    virtual ~hkReferencedObject_00ddbfe8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ddbfe8* b = static_cast<hkReferencedObject_00ddbfe8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ddbfe8* b = static_cast<hkReferencedObject_00ddbfe8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ddbfe8> struct hkArray_00ddbfe8 { T_00ddbfe8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ddbfe8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ddbfe8(hkFinishLoadedObjectFlag_00ddbfe8) {}
  ~hkArray_00ddbfe8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddbfe8), 24); }
  T_00ddbfe8& operator[](int i) { return m_data[i]; } const T_00ddbfe8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ddbfe8* begin() { return m_data; }
  void pushBack(const T_00ddbfe8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ddbfe8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00ddbfe8 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00ddbfe8* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00ddbfe8 { const char* n; u32 t; u32 w; }; struct E4_00ddbfe8 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00ddbfe8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00ddbfe8*)p)->n = n; ((E3_00ddbfe8*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00ddbfe8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00ddbfe8* e = (E4_00ddbfe8*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Ri_00ddbfe8; struct Cb_00ddbfe8; struct Co_00ddbfe8; struct Sh_00ddbfe8 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void rc(const Ri_00ddbfe8& r, const Cb_00ddbfe8& b, Co_00ddbfe8& c) const; }; struct Ct_00ddbfe8 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual const Sh_00ddbfe8* cs(u32 k, void* b) const; }; struct S0_00ddbfe8 { virtual void s0(); u32 z[3]; }; struct Ms_00ddbfe8 : S0_00ddbfe8, Ct_00ddbfe8 { }; struct Rf_00ddbfe8 { virtual hkBool_00ddbfe8 ok(const Ri_00ddbfe8& r, const Ms_00ddbfe8& s, const Ct_00ddbfe8& c, u32 k) const; }; struct Ri_00ddbfe8 { u32 z[9]; const Rf_00ddbfe8* m_36; }; struct Cb_00ddbfe8 { const Sh_00ddbfe8* m_0; u32 m_4; const void* m_8; const Cb_00ddbfe8* m_12; }; struct Cp_00ddbfe8 { u32 z[8]; const Ms_00ddbfe8* m_32; const u32* m_36; int m_40; void rc(const Ri_00ddbfe8& r, const Cb_00ddbfe8& b, Co_00ddbfe8& c) const; };
void Cp_00ddbfe8::rc(const Ri_00ddbfe8& r, const Cb_00ddbfe8& b, Co_00ddbfe8& c) const { tm("TtrcConvxPiece"); for (int i = 0; i < m_40; i++) { if (r.m_36) { if (!r.m_36->ok(r, *m_32, *m_32, m_36[i])) continue; } __attribute__((aligned(16))) char bf[256]; const Sh_00ddbfe8* s = m_32->cs(m_36[i], bf); Cb_00ddbfe8 d; d.m_0 = s; d.m_8 = b.m_8; d.m_4 = i; d.m_12 = &b; s->rc(r, d, c); } tm("Et"); }
// as ._ZNK11Cp_00ddbfe82rcERK11Ri_00ddbfe8RK11Cb_00ddbfe8R11Co_00ddbfe8 00ddbfe8
