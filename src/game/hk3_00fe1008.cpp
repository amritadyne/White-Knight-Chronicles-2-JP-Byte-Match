// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe1008 { char m_bool; hkBool_00fe1008() {} hkBool_00fe1008(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe1008 { int m_finishing; };
struct hkThreadMemory_00fe1008 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe1008* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe1008 {  virtual ~hkBaseObject_00fe1008() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe1008 : hkBaseObject_00fe1008 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fe1008() { m_referenceCount = 1; } 
    hkReferencedObject_00fe1008(hkFinishLoadedObjectFlag_00fe1008) {}
    virtual ~hkReferencedObject_00fe1008() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe1008* b = static_cast<hkReferencedObject_00fe1008*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe1008* b = static_cast<hkReferencedObject_00fe1008*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe1008> struct hkArray_00fe1008 { T_00fe1008* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe1008() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe1008(hkFinishLoadedObjectFlag_00fe1008) {}
  ~hkArray_00fe1008() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe1008), 24); }
  T_00fe1008& operator[](int i) { return m_data[i]; } const T_00fe1008& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe1008* begin() { return m_data; }
  void pushBack(const T_00fe1008& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe1008)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cd_00fe1008 { const struct Sh_00fe1008* m_0; u32 m_4, m_8, m_12; }; struct Sh_00fe1008 { u32 z[3]; int m_12; }; struct Co_00fe1008 { u32 z; float m_4; }; struct In_00fe1008; typedef void (*Fp)(const Cd_00fe1008& a, const Cd_00fe1008& b, const In_00fe1008& i, Co_00fe1008& c, void* s); struct Fe_00fe1008 { Fp f0, f1, f2, f3, f4; }; struct Di_00fe1008 { const Fe_00fe1008& ge(int a, int b) const { return m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00fe1008 m_2464[4]; }; struct Dp_00fe1008 { const Di_00fe1008* v; const Di_00fe1008* operator->() const { return v; } }; struct In_00fe1008 { Dp_00fe1008 m_0; }; struct Bh_00fe1008 { u32 z; u8 y; s8 m_5; }; static inline const Cd_00fe1008* ow(const Bh_00fe1008* h) { return (const Cd_00fe1008*)((const char*)h + h->m_5); } struct Fi_00fe1008 { virtual ~Fi_00fe1008(); virtual void a(); virtual void b(); virtual hkBool_00fe1008 en(const Cd_00fe1008& a, const Cd_00fe1008& b) const; }; struct Wc_00fe1008 { virtual float ad(const Bh_00fe1008* h, int i); Fi_00fe1008* m_4; Co_00fe1008* m_8; const Cd_00fe1008* m_12; int m_16; u32 z[3]; In_00fe1008 m_32; }; float Wc_00fe1008::ad(const Bh_00fe1008* h, int i) { const Cd_00fe1008* c = ow(h); const Sh_00fe1008* s = c->m_0; if (s && c != m_12) { if (m_4->en(*m_12, *c)) { Fp fn = m_32.m_0->ge(m_16, s->m_12).f3; fn(*m_12, *c, m_32, *m_8, 0); } } return m_8->m_4; }
// as ._ZN11Wc_00fe10082adEPK11Bh_00fe1008i 00fe1008
