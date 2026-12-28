// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fdd984_00fdd984 { char m_bool; hkBool_00fdd984_00fdd984() {} hkBool_00fdd984_00fdd984(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fdd984_00fdd984 { int m_finishing; };
struct hkThreadMemory_00fdd984_00fdd984 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fdd984_00fdd984* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fdd984_00fdd984 {  virtual ~hkBaseObject_00fdd984_00fdd984() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fdd984_00fdd984 : hkBaseObject_00fdd984_00fdd984 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fdd984_00fdd984() { m_referenceCount = 1; } 
    hkReferencedObject_00fdd984_00fdd984(hkFinishLoadedObjectFlag_00fdd984_00fdd984) {}
    virtual ~hkReferencedObject_00fdd984_00fdd984() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fdd984_00fdd984* b = static_cast<hkReferencedObject_00fdd984_00fdd984*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fdd984_00fdd984* b = static_cast<hkReferencedObject_00fdd984_00fdd984*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fdd984_00fdd984> struct hkArray_00fdd984_00fdd984 { T_00fdd984_00fdd984* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fdd984_00fdd984() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fdd984_00fdd984(hkFinishLoadedObjectFlag_00fdd984_00fdd984) {}
  ~hkArray_00fdd984_00fdd984() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fdd984_00fdd984), 24); }
  T_00fdd984_00fdd984& operator[](int i) { return m_data[i]; } const T_00fdd984_00fdd984& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fdd984_00fdd984* begin() { return m_data; }
  void pushBack(const T_00fdd984_00fdd984& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fdd984_00fdd984)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cd_00fdd984_00fdd984 { const struct Sh_00fdd984_00fdd984* m_0; u32 m_4, m_8, m_12; }; struct Sh_00fdd984_00fdd984 { u32 z[3]; int m_12; }; struct Co_00fdd984_00fdd984 { u32 z; float m_4; }; struct In_00fdd984_00fdd984; typedef void (*Fp)(const Cd_00fdd984_00fdd984& a, const Cd_00fdd984_00fdd984& b, const In_00fdd984_00fdd984& i, Co_00fdd984_00fdd984& c, void* s); struct Fe_00fdd984_00fdd984 { Fp f0, f1, f2, f3, f4; }; struct Di_00fdd984_00fdd984 { const Fe_00fdd984_00fdd984& ge(int a, int b) const { return m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00fdd984_00fdd984 m_2464[4]; }; struct Dp_00fdd984_00fdd984 { const Di_00fdd984_00fdd984* v; const Di_00fdd984_00fdd984* operator->() const { return v; } }; struct In_00fdd984_00fdd984 { Dp_00fdd984_00fdd984 m_0; }; struct Bh_00fdd984_00fdd984 { u32 z; u8 y; s8 m_5; }; static inline const Cd_00fdd984_00fdd984* ow(const Bh_00fdd984_00fdd984* h) { return (const Cd_00fdd984_00fdd984*)((const char*)h + h->m_5); } struct Fi_00fdd984_00fdd984 { virtual ~Fi_00fdd984_00fdd984(); virtual hkBool_00fdd984_00fdd984 en(const Cd_00fdd984_00fdd984& a, const Cd_00fdd984_00fdd984& b) const; }; struct Wc_00fdd984_00fdd984 { virtual float ad(const Bh_00fdd984_00fdd984* h, int i); u32 z1; Fi_00fdd984_00fdd984* m_8; Co_00fdd984_00fdd984* m_12; void* m_16; const Cd_00fdd984_00fdd984* m_20; int m_24; u32 z; In_00fdd984_00fdd984 m_32; }; float Wc_00fdd984_00fdd984::ad(const Bh_00fdd984_00fdd984* h, int i) { const Cd_00fdd984_00fdd984* c = ow(h); const Sh_00fdd984_00fdd984* s = c->m_0; if (!s) return m_12->m_4; if (c != m_20) { if (m_8->en(*m_20, *c)) { Fp fn = m_32.m_0->ge(m_24, s->m_12).f3; fn(*m_20, *c, m_32, *m_12, m_16); } } return m_12->m_4; }
// as ._ZN20Wc_00fdd984_00fdd9842adEPK20Bh_00fdd984_00fdd984i 00fdd984
