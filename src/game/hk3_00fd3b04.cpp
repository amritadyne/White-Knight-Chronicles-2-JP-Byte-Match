// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd3b04 { char m_bool; hkBool_00fd3b04() {} hkBool_00fd3b04(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd3b04 { int m_finishing; };
struct hkThreadMemory_00fd3b04 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd3b04* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd3b04 { hkBaseObject_00fd3b04() {} virtual ~hkBaseObject_00fd3b04() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd3b04 : hkBaseObject_00fd3b04 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00fd3b04() { m_referenceCount = 1; } 
    hkReferencedObject_00fd3b04(hkFinishLoadedObjectFlag_00fd3b04) {}
    virtual ~hkReferencedObject_00fd3b04() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd3b04* b = static_cast<hkReferencedObject_00fd3b04*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd3b04* b = static_cast<hkReferencedObject_00fd3b04*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd3b04> struct hkArray_00fd3b04 { T_00fd3b04* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd3b04() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd3b04(hkFinishLoadedObjectFlag_00fd3b04) {}
  ~hkArray_00fd3b04() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd3b04), 24); }
  T_00fd3b04& operator[](int i) { return m_data[i]; } const T_00fd3b04& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd3b04* begin() { return m_data; }
  void pushBack(const T_00fd3b04& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd3b04)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TI_00fd3b04 { u32 z[3]; const void* m_12; }; struct TR_00fd3b04 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void x(const void* k, const void* v); void r(const TI_00fd3b04* t, const void* v) { if (t->m_12) x(t->m_12, v); } void m(const TI_00fd3b04* const* a, const void* const* b); };
void TR_00fd3b04::m(const TI_00fd3b04* const* a, const void* const* b) { const TI_00fd3b04* const* p = a; const void* const* q = b; while (*p && *q) { r(*p, *q); p++; q++; } }
// as ._ZN11TR_00fd3b041mEPKPK11TI_00fd3b04PKPKv 00fd3b04
