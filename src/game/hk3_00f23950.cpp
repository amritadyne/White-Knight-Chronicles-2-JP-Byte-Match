// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f23950 { char m_bool; hkBool_00f23950() {} hkBool_00f23950(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f23950 { int m_finishing; };
struct hkThreadMemory_00f23950 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f23950* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f23950 {  virtual ~hkBaseObject_00f23950() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f23950 : hkBaseObject_00f23950 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f23950() { m_referenceCount = 1; } 
    hkReferencedObject_00f23950(hkFinishLoadedObjectFlag_00f23950) {}
    virtual ~hkReferencedObject_00f23950() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f23950* b = static_cast<hkReferencedObject_00f23950*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f23950* b = static_cast<hkReferencedObject_00f23950*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f23950> struct hkArray_00f23950 { T_00f23950* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f23950() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f23950(hkFinishLoadedObjectFlag_00f23950) {}
  ~hkArray_00f23950() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f23950), 24); }
  T_00f23950& operator[](int i) { return m_data[i]; } const T_00f23950& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f23950* begin() { return m_data; }
  void pushBack(const T_00f23950& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23950)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" int fn_00c872e8(const char*, const char*); struct Vr_00f23950 { u32 z[29]; const char* m_116; }; struct Gr_00f23950 { u32 z[2]; hkArray_00f23950<Vr_00f23950*> m_8; }; struct SY_00f23950 { u32 z[3]; hkArray_00f23950<Gr_00f23950*> m_12; Vr_00f23950* gv(const char* n) const; }; Vr_00f23950* SY_00f23950::gv(const char* n) const { const hkArray_00f23950<Gr_00f23950*>& a = m_12; for (int i = 0; i < a.m_size; i++) { Gr_00f23950* g = a[i]; for (int j = 0; j < g->m_8.m_size; j++) { Vr_00f23950* v = g->m_8[j]; if (v->m_116 && fn_00c872e8(v->m_116, n) == 0) return v; } } return 0; }
// as ._ZNK11SY_00f239502gvEPKc 00f23950
