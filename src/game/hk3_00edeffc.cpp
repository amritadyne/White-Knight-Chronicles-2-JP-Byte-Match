// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00edeffc { char m_bool; hkBool_00edeffc() {} hkBool_00edeffc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00edeffc { int m_finishing; };
struct hkThreadMemory_00edeffc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00edeffc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00edeffc {  virtual ~hkBaseObject_00edeffc() ; virtual void __first_virtual(); };
struct hkReferencedObject_00edeffc : hkBaseObject_00edeffc {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00edeffc() { m_referenceCount = 1; } hkReferencedObject_00edeffc(const hkReferencedObject_00edeffc&) { m_referenceCount = 1; }
    hkReferencedObject_00edeffc(hkFinishLoadedObjectFlag_00edeffc) {}
    virtual ~hkReferencedObject_00edeffc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00edeffc* b = static_cast<hkReferencedObject_00edeffc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00edeffc* b = static_cast<hkReferencedObject_00edeffc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00edeffc> struct hkArray_00edeffc { T_00edeffc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00edeffc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00edeffc(hkFinishLoadedObjectFlag_00edeffc) {}
  ~hkArray_00edeffc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00edeffc), 24); }
  T_00edeffc& operator[](int i) { return m_data[i]; } const T_00edeffc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00edeffc* begin() { return m_data; }
  void pushBack(const T_00edeffc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00edeffc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Co_00edeffc { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void c0(const char* n, const void* p, const void* q); virtual void c1(); virtual void ac(int k, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); struct Mp_00edeffc { u32 m_0; u32 a, b; int sz() const __asm__("fn_00cb7cc8"); }; struct Rb_00edeffc { void st(Co_00edeffc& c, const void* k) const __asm__("fn_00c91590"); }; struct Ev_00edeffc { u32 z[28]; }; template<class T_00edeffc> static inline void aa(Co_00edeffc& c, const char* n, int k, const hkArray_00edeffc<T_00edeffc>& a) { if (a.m_capacityAndFlags >= 0) { const int al = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00edeffc)); c.ac(k, n, a.m_data, a.m_size * sizeof(T_00edeffc), al); } } struct MS_00edeffc : Rb_00edeffc { u32 z[12]; hkArray_00edeffc<Ev_00edeffc> m_48; Mp_00edeffc m_60; void* m_72; void st(Co_00edeffc& c) const; }; extern const char ck[] __asm__("lbl_0157d240"); extern const void* g_0157d240;
void MS_00edeffc::st(Co_00edeffc& c) const { aa(c, "toiEvents", 3, m_48); const Mp_00edeffc& mp = m_60; c.c0("toiResourceManager", m_72, 0); { const int n = mp.sz(); const int al = fn_00cd9adc(n); c.ac(1, "entitiesNeedingPsiCollisionDetection", (const void*)mp.m_0, n, al); } Rb_00edeffc::st(c, ck); }
// as ._ZNK11MS_00edeffc2stER11Co_00edeffc 00edeffc
