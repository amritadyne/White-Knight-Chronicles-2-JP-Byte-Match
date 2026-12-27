// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd0058 { char m_bool; hkBool_00dd0058() {} hkBool_00dd0058(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd0058 { int m_finishing; };
struct hkThreadMemory_00dd0058 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd0058* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd0058 {  virtual ~hkBaseObject_00dd0058() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd0058 : hkBaseObject_00dd0058 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd0058() { m_referenceCount = 1; } 
    hkReferencedObject_00dd0058(hkFinishLoadedObjectFlag_00dd0058) {}
    virtual ~hkReferencedObject_00dd0058() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd0058* b = static_cast<hkReferencedObject_00dd0058*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd0058* b = static_cast<hkReferencedObject_00dd0058*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd0058> struct hkArray_00dd0058 { T_00dd0058* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd0058() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd0058(hkFinishLoadedObjectFlag_00dd0058) {}
  ~hkArray_00dd0058() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd0058), 24); }
  T_00dd0058& operator[](int i) { return m_data[i]; } const T_00dd0058& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd0058* begin() { return m_data; }
  void pushBack(const T_00dd0058& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd0058)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00dd0058 { u32 z[3]; int m_12; }; struct Cl_00dd0058; struct Cd_00dd0058 { const Sh_00dd0058* m_0; u32 m_4; const void* m_8; const Cd_00dd0058* m_12; const Cd_00dd0058* rt() const { const Cd_00dd0058* c = this; while (c->m_12) c = c->m_12; return c; } }; struct Ph_00dd0058 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void ad(const Cd_00dd0058& a, const Cd_00dd0058& b, Cl_00dd0058& c) const; };
void* f_00dd0058(const Cd_00dd0058& a, const Cd_00dd0058& b, Cl_00dd0058& c) { if (a.m_0->m_12 == 29) ((const Ph_00dd0058*)a.m_0)->ad(*a.rt(), *b.rt(), c); if (b.m_0->m_12 == 29) ((const Ph_00dd0058*)b.m_0)->ad(*b.rt(), *a.rt(), c); return 0; }
// as ._Z10f_00dd0058RK11Cd_00dd0058S1_R11Cl_00dd0058 00dd0058
