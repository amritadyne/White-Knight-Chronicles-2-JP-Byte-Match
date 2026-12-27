// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fc67c0 { char m_bool; hkBool_00fc67c0() {} hkBool_00fc67c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fc67c0 { int m_finishing; };
struct hkThreadMemory_00fc67c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fc67c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fc67c0 {  virtual ~hkBaseObject_00fc67c0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fc67c0 : hkBaseObject_00fc67c0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00fc67c0() : m_referenceCount(1) {} hkReferencedObject_00fc67c0(const hkReferencedObject_00fc67c0&) { m_referenceCount = 1; }
    hkReferencedObject_00fc67c0(hkFinishLoadedObjectFlag_00fc67c0) {}
    virtual ~hkReferencedObject_00fc67c0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fc67c0* b = static_cast<hkReferencedObject_00fc67c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fc67c0* b = static_cast<hkReferencedObject_00fc67c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fc67c0> struct hkArray_00fc67c0 { T_00fc67c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fc67c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fc67c0(hkFinishLoadedObjectFlag_00fc67c0) {}
  ~hkArray_00fc67c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fc67c0), 24); }
  T_00fc67c0& operator[](int i) { return m_data[i]; } const T_00fc67c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fc67c0* begin() { return m_data; }
  void pushBack(const T_00fc67c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fc67c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ct2_00fc67c0; struct Bd_00fc67c0 { u32 z[2]; void* m_8; }; struct Wd_00fc67c0 { void ab(Bd_00fc67c0* const* b, int n, int a) __asm__("fn_010575a4"); void ac(Ct2_00fc67c0* c) __asm__("fn_010575b4"); void uf(Bd_00fc67c0* b, int m, int s) __asm__("fn_010575c4"); }; enum Rs { OK_, FAIL_ }; struct Ri_00fc67c0 : hkReferencedObject_00fc67c0 { hkArray_00fc67c0<Bd_00fc67c0*> m_8; hkArray_00fc67c0<Ct2_00fc67c0*> m_20; void* gw() const { Bd_00fc67c0* b = m_8[0]; return b ? b->m_8 : 0; } Rs aw(Wd_00fc67c0* w, hkBool_00fc67c0 u); }; Rs Ri_00fc67c0::aw(Wd_00fc67c0* w, hkBool_00fc67c0 u) { if (gw()) return FAIL_; hkArray_00fc67c0<Bd_00fc67c0*>& b = m_8; hkArray_00fc67c0<Ct2_00fc67c0*>& c = m_20; w->ab(b.m_data, b.m_size, 1);  for (int i = 0; i < c.m_size; i++) w->ac(c[i]); if (u) { const int n = b.m_size; for (int i = 0; i < n; i++) w->uf(b[i], 1, 0); } return OK_; }
// as ._ZN11Ri_00fc67c02awEP11Wd_00fc67c015hkBool_00fc67c0 00fc67c0
