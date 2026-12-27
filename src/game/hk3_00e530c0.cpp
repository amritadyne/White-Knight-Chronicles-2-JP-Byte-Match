// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e530c0 { char m_bool; hkBool_00e530c0() {} hkBool_00e530c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e530c0 { int m_finishing; };
struct hkThreadMemory_00e530c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e530c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e530c0 { hkBaseObject_00e530c0() {} virtual ~hkBaseObject_00e530c0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e530c0 : hkBaseObject_00e530c0 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e530c0() : m_referenceCount(1) {} 
    hkReferencedObject_00e530c0(hkFinishLoadedObjectFlag_00e530c0) {}
    virtual ~hkReferencedObject_00e530c0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e530c0* b = static_cast<hkReferencedObject_00e530c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e530c0* b = static_cast<hkReferencedObject_00e530c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e530c0> struct hkArray_00e530c0 { T_00e530c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e530c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e530c0(hkFinishLoadedObjectFlag_00e530c0) {}
  ~hkArray_00e530c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e530c0), 24); }
  T_00e530c0& operator[](int i) { return m_data[i]; } const T_00e530c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e530c0* begin() { return m_data; }
  void pushBack(const T_00e530c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e530c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct En_00e530c0 { char z[42]; s8 m_42; }; struct FT_00e530c0 { char z[8]; u16 m_8; char y[70]; }; struct CF_00e530c0 { char z[6832]; s8 m_t[176]; FT_00e530c0 m_e[8]; }; struct WO_00e530c0 { char z[124]; CF_00e530c0* m_124; };
struct CI_00e530c0; struct EN_00e530c0 : En_00e530c0 {}; struct SCD_00e530c0 : hkReferencedObject_00e530c0 { u32 z[10]; SCD_00e530c0(CI_00e530c0* c, EN_00e530c0* a, EN_00e530c0* b) __asm__("fn_00e64d50"); virtual void z0(); }; 
struct CI_00e530c0 : hkReferencedObject_00e530c0 { u32 m_8; void* m_12; void* m_16; void* m_20; void* m_24; u32 z28[6]; int m_52; CI_00e530c0(int p) __asm__("fn_00dea0f0"); void setPriority(int p) __asm__("fn_00dea300"); virtual void z1(); };
struct CM_00e530c0 : hkReferencedObject_00e530c0 { int m_8; CM_00e530c0() { m_8 = 0; } virtual void a0(); }; struct DCM_00e530c0 : CM_00e530c0 { WO_00e530c0* m_w; DCM_00e530c0() {} virtual void a1(); };
struct SC_00e530c0 : DCM_00e530c0 { u16 m_16, m_18; SCD_00e530c0 m_c; CI_00e530c0 m_i; SC_00e530c0(WO_00e530c0* w, EN_00e530c0* a, EN_00e530c0* b); virtual void a2(); };
SC_00e530c0::SC_00e530c0(WO_00e530c0* w, EN_00e530c0* a, EN_00e530c0* b) : m_c(&m_i, a, b), m_i(1) { m_i.m_12 = &m_c; m_i.m_20 = a; m_i.m_24 = b; m_w = w; m_i.m_52 = -1; m_18 = 0; m_16 = 0; m_c.m_memSizeAndFlags = 0; m_i.m_memSizeAndFlags = 0; CF_00e530c0* f = w->m_124; int t = f->m_t[a->m_42 * 10 + b->m_42]; m_i.setPriority(f->m_e[t].m_8); }
// as ._ZN11SC_00e530c0C1EP11WO_00e530c0P11EN_00e530c0S3_ 00e530c0
// as ._ZN11SC_00e530c0C2EP11WO_00e530c0P11EN_00e530c0S3_ 00e532a4
