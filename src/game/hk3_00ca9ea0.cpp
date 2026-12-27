// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca9ea0 { char m_bool; hkBool_00ca9ea0() {} hkBool_00ca9ea0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca9ea0 { int m_finishing; };
struct hkThreadMemory_00ca9ea0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca9ea0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca9ea0 {  virtual ~hkBaseObject_00ca9ea0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca9ea0 : hkBaseObject_00ca9ea0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca9ea0() { m_referenceCount = 1; } 
    hkReferencedObject_00ca9ea0(hkFinishLoadedObjectFlag_00ca9ea0) {}
    virtual ~hkReferencedObject_00ca9ea0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca9ea0* b = static_cast<hkReferencedObject_00ca9ea0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca9ea0* b = static_cast<hkReferencedObject_00ca9ea0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca9ea0> struct hkArray_00ca9ea0 { T_00ca9ea0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca9ea0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca9ea0(hkFinishLoadedObjectFlag_00ca9ea0) {}
  ~hkArray_00ca9ea0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca9ea0), 24); }
  T_00ca9ea0& operator[](int i) { return m_data[i]; } const T_00ca9ea0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca9ea0* begin() { return m_data; }
  void pushBack(const T_00ca9ea0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca9ea0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TM3_00ca9ea0 { u32 z[9]; int m_max; struct FL_00ca9ea0 { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
  void fr(int row, void* p, int c) { if (m_free[row].cnt >= m_max) full(row, p, c); else m_free[row].put(p); } };
struct Q0_00ca9ea0 { void q() const __asm__("fn_00c97520"); };
struct ST_00ca9ea0 { u32 z[10]; ~ST_00ca9ea0() __asm__("fn_00cd8650"); void operator delete(void* p) { ((TM3_00ca9ea0*)TM)->fr(4, p, 22); } }; struct SB_00ca9ea0 { u32 z[4]; ~SB_00ca9ea0() __asm__("fn_00cb6928"); void operator delete(void* p) { ((TM3_00ca9ea0*)TM)->fr(1, p, 1); } };
struct JP_00ca9ea0 : hkReferencedObject_00ca9ea0 { virtual ~JP_00ca9ea0() {} virtual void j0(); };
struct SP_00ca9ea0 : JP_00ca9ea0 { hkReferencedObject_00ca9ea0* m_8; int m_12; u32 z[3]; SB_00ca9ea0* m_28; u32 z32; ST_00ca9ea0* m_36[6]; virtual ~SP_00ca9ea0(); virtual void p0(); };
SP_00ca9ea0::~SP_00ca9ea0() { ((Q0_00ca9ea0*)m_8)->q(); m_8->removeReference(); for (int i = 0; i < m_12; i++) { delete m_36[i]; } delete m_28; }
// as ._ZN11SP_00ca9ea0D1Ev 00ca9ea0
// as ._ZN11SP_00ca9ea0D2Ev 00caa250
