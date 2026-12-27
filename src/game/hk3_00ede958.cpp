// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ede958 { char m_bool; hkBool_00ede958() {} hkBool_00ede958(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ede958 { int m_finishing; };
struct hkThreadMemory_00ede958 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ede958* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ede958 { hkBaseObject_00ede958() {} virtual ~hkBaseObject_00ede958() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ede958 : hkBaseObject_00ede958 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00ede958() { m_referenceCount = 1; } 
    hkReferencedObject_00ede958(hkFinishLoadedObjectFlag_00ede958) {}
    virtual ~hkReferencedObject_00ede958() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ede958* b = static_cast<hkReferencedObject_00ede958*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ede958* b = static_cast<hkReferencedObject_00ede958*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ede958> struct hkArray_00ede958 { T_00ede958* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ede958() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ede958(hkFinishLoadedObjectFlag_00ede958) {}
  ~hkArray_00ede958() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ede958), 24); }
  T_00ede958& operator[](int i) { return m_data[i]; } const T_00ede958& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ede958* begin() { return m_data; }
  void pushBack(const T_00ede958& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ede958)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Bd_00ede958 { u8 z[28]; signed char m_28; }; struct Mo_00ede958 { const Bd_00ede958* b; u32 y; float m_8; }; struct Cq_00ede958 { float f; u32 z[19]; }; struct Wd_00ede958 { u8 z[7008]; Cq_00ede958 q[8]; }; struct Wi_00ede958 { const Wd_00ede958* w; };
int f_00ede958(void*, const Mo_00ede958& m, const float* a, int n, const Wi_00ede958& w, float s) { float l = m.m_8 * w.w->q[m.b->m_28].f; int r = -1; for (int i = 0; i < n; i++) { const float t = l; float v = __builtin_fabsf(a[i]) * s; if (t < v) { l = v; r = i; } } return r; }
// as ._Z10f_00ede958PvRK11Mo_00ede958PKfiRK11Wi_00ede958f 00ede958
