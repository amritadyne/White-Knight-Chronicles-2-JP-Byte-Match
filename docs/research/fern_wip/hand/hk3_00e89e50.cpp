// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e89e50 { char m_bool; hkBool_00e89e50() {} hkBool_00e89e50(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e89e50 { int m_finishing; };
struct hkThreadMemory_00e89e50 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e89e50* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e89e50 {  virtual ~hkBaseObject_00e89e50() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e89e50 : hkBaseObject_00e89e50 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e89e50() : m_referenceCount(1) {} hkReferencedObject_00e89e50(const hkReferencedObject_00e89e50&) { m_referenceCount = 1; }
    hkReferencedObject_00e89e50(hkFinishLoadedObjectFlag_00e89e50) {}
    virtual ~hkReferencedObject_00e89e50() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e89e50* b = static_cast<hkReferencedObject_00e89e50*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e89e50* b = static_cast<hkReferencedObject_00e89e50*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e89e50> struct hkArray_00e89e50 { T_00e89e50* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e89e50() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e89e50(hkFinishLoadedObjectFlag_00e89e50) {}
  ~hkArray_00e89e50() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e89e50), 24); }
  T_00e89e50& operator[](int i) { return m_data[i]; } const T_00e89e50& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e89e50* begin() { return m_data; }
  void pushBack(const T_00e89e50& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e89e50)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ep_00e89e50 { u16 v, k; }; template <class T_00e89e50> struct Hk_00e89e50 { T_00e89e50* d; int n; int cap; T_00e89e50& operator[](int i) { return d[i]; }  void r(int, int) __asm__("fn_00c86700"); void rs(int k) { const int o = cap & 0x3fffffff; if (k > o) { const int c2 = 2 * o; r(k < c2 ? c2 : k, sizeof(T_00e89e50)); } } }; struct Ax_00e89e50 { Hk_00e89e50<Ep_00e89e50> m_0; void in(int o, u32 k, u16 a, u16 b, u16& ia, u16& ib); };
void Ax_00e89e50::in(int o, u32 k, u16 a, u16 b, u16& ia, u16& ib) { const int m = m_0.n + 2; m_0.rs(m); m_0.n = m; const int z = m - 3; Ep_00e89e50* p = m_0.d + z; p[2] = p[0]; --p; while (p->v > (u16)b) { p[2] = p[0]; --p; } while (p->v == (u16)b && p->k > k) { p[2] = p[0]; --p; } p[2].k = k; p[2].v = b; ib = (p - m_0.d) + 2; while (p->v > (u16)a) { p[1] = p[0]; --p; } while (p->v == (u16)a && p->k > k) { p[1] = p[0]; --p; } p[1].v = a; p[1].k = k; ia = (p - m_0.d) + 1; }
// as ._ZN11Ax_00e89e502inEijttRtS0_ 00e89e50
