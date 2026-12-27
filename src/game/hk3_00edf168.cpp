// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00edf168 { char m_bool; hkBool_00edf168() {} hkBool_00edf168(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00edf168 { int m_finishing; };
struct hkThreadMemory_00edf168 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00edf168* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00edf168 {  virtual ~hkBaseObject_00edf168() {} virtual void __first_virtual(); };
struct hkReferencedObject_00edf168 : hkBaseObject_00edf168 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00edf168() { m_referenceCount = 1; } 
    hkReferencedObject_00edf168(hkFinishLoadedObjectFlag_00edf168) {}
    virtual ~hkReferencedObject_00edf168() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00edf168* b = static_cast<hkReferencedObject_00edf168*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00edf168* b = static_cast<hkReferencedObject_00edf168*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00edf168> struct hkArray_00edf168 { T_00edf168* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00edf168() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00edf168(hkFinishLoadedObjectFlag_00edf168) {}
  ~hkArray_00edf168() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00edf168), 24); }
  T_00edf168& operator[](int i) { return m_data[i]; } const T_00edf168& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00edf168* begin() { return m_data; }
  void pushBack(const T_00edf168& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00edf168)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wo_00edf168 { u8 z[852]; int m_852; }; struct Sb_00edf168 { virtual void s0(); u32 z[3]; char m_16; u32 y[7]; Sb_00edf168(Wo_00edf168* w) __asm__("._ZN13hkpSimulationC2EP8hkpWorld"); }; struct M6_00edf168 { u32 z[3]; M6_00edf168() __asm__("fn_00cb8350"); }; struct E1_00edf168 { u32 z[28]; }; struct Ay_00edf168 { E1_00edf168* d; int n; int c; Ay_00edf168() : d(0), n(0), c(0x80000000) {} void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 112); } } }; struct Cx_00edf168 { u32 a; u16 m_4; u16 y; u32 x; Cx_00edf168() __asm__("._ZN15unk_00eef688_a0C2Ev"); static void* operator new(unsigned int) { hkThreadMemory_00edf168* t = TM; Cx_00edf168* p = (Cx_00edf168*)t->allocateChunk(12, 22); p->m_4 = 12; return p; } }; struct MS_00edf168 : Sb_00edf168 { Ay_00edf168 m_48; M6_00edf168 m_60; Cx_00edf168* m_72; int m_76; MS_00edf168(Wo_00edf168* w); virtual void s0(); };
MS_00edf168::MS_00edf168(Wo_00edf168* w) : Sb_00edf168(w) { m_16 = 1; m_72 = new Cx_00edf168; m_76 = 0; m_48.rv(w->m_852); }
// as ._ZN11MS_00edf168C1EP11Wo_00edf168 00edf168
