// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e03c80 { char m_bool; hkBool_00e03c80() {} hkBool_00e03c80(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e03c80 { int m_finishing; };
struct hkThreadMemory_00e03c80 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e03c80* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e03c80 {  virtual ~hkBaseObject_00e03c80() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e03c80 : hkBaseObject_00e03c80 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e03c80() { m_referenceCount = 1; } 
    hkReferencedObject_00e03c80(hkFinishLoadedObjectFlag_00e03c80) {}
    virtual ~hkReferencedObject_00e03c80() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e03c80* b = static_cast<hkReferencedObject_00e03c80*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e03c80* b = static_cast<hkReferencedObject_00e03c80*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e03c80> struct hkArray_00e03c80 { T_00e03c80* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e03c80() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e03c80(hkFinishLoadedObjectFlag_00e03c80) {}
  ~hkArray_00e03c80() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e03c80), 24); }
  T_00e03c80& operator[](int i) { return m_data[i]; } const T_00e03c80& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e03c80* begin() { return m_data; }
  void pushBack(const T_00e03c80& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e03c80)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cd_00e03c80 { const struct Sh_00e03c80* m_0; u32 m_4, m_8, m_12; }; struct Sh_00e03c80 { u32 z[3]; int m_12; }; struct Co_00e03c80 { u32 z; hkBool_00e03c80 m_4; }; struct In_00e03c80; typedef void (*Fp)(const Cd_00e03c80& a, const Cd_00e03c80& b, const In_00e03c80& i, Co_00e03c80& c); struct Fe_00e03c80 { Fp f0, f1, f2, f3, f4; }; struct Di_00e03c80 { const Fe_00e03c80& ge(int a, int b) const { return m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00e03c80 m_2464[4]; }; struct Dp_00e03c80 { const Di_00e03c80* v; const Di_00e03c80* operator->() const { return v; } }; struct In_00e03c80 { Dp_00e03c80 m_0; }; struct Bh_00e03c80 { u32 z; u8 y; s8 m_5; }; static inline const Cd_00e03c80* ow(const Bh_00e03c80* h) { return (const Cd_00e03c80*)((const char*)h + h->m_5); } struct Wd_00e03c80 { u32 z[29]; const In_00e03c80* m_116; }; struct Ph_00e03c80 { u32 z[2]; Wd_00e03c80* m_8; u32 y; Cd_00e03c80 m_16; u32 x[76]; hkArray_00e03c80<const Cd_00e03c80*> m_336; void gp(Co_00e03c80& c, const In_00e03c80* i); }; void Ph_00e03c80::gp(Co_00e03c80& c, const In_00e03c80* in) { if (!in) in = m_8->m_116; hkArray_00e03c80<const Cd_00e03c80*>& a = m_336; const Di_00e03c80* v = in->m_0.v; for (int i = a.m_size - 1; i >= 0; i--) { const Cd_00e03c80* o = a[i]; Fp fn = v->ge(m_16.m_0->m_12, o->m_0->m_12).f1; fn(m_16, *o, *in, c); if (c.m_4) break; } }
// as ._ZN11Ph_00e03c802gpER11Co_00e03c80PK11In_00e03c80 00e03c80
