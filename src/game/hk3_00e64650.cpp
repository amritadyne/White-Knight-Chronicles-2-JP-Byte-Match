// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e64650 { char m_bool; hkBool_00e64650() {} hkBool_00e64650(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e64650 { int m_finishing; };
struct hkThreadMemory_00e64650 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e64650* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e64650 {  virtual ~hkBaseObject_00e64650() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e64650 : hkBaseObject_00e64650 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e64650() { m_referenceCount = 1; } hkReferencedObject_00e64650(const hkReferencedObject_00e64650&) { m_referenceCount = 1; }
    hkReferencedObject_00e64650(hkFinishLoadedObjectFlag_00e64650) {}
    virtual ~hkReferencedObject_00e64650() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e64650* b = static_cast<hkReferencedObject_00e64650*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e64650* b = static_cast<hkReferencedObject_00e64650*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e64650> struct hkArray_00e64650 { T_00e64650* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e64650() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e64650(hkFinishLoadedObjectFlag_00e64650) {}
  ~hkArray_00e64650() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e64650), 24); }
  T_00e64650& operator[](int i) { return m_data[i]; } const T_00e64650& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e64650* begin() { return m_data; }
  void pushBack(const T_00e64650& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e64650)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct At_00e64650 { u16 m_0, m_2; u32 m_4[7]; void in() { m_0 = 0; m_2 = 3; for (int i = 0; i < 7; i++) m_4[i] = 0; } }; struct Bk_00e64650 { u16 m_0, m_2; u32 y[3]; At_00e64650 m_16; }; struct Bo_00e64650 { u8 z[205]; u8 m_205; }; extern "C" Bk_00e64650* fn_00e55d80(int n, int a, int b, int t); struct IA_00e64650 { u32* d; int n; int c; u32 b[3]; IA_00e64650() : d(b), n(0), c(0x80000008) {} }; struct CD_00e64650 : hkReferencedObject_00e64650 { u32 m_8; CD_00e64650() : m_8(0) {} virtual ~CD_00e64650(); virtual void c0(); }; struct GC_00e64650 : CD_00e64650 { IA_00e64650 m_12; void* m_36; Bk_00e64650* m_40; u32 m_44; GC_00e64650(void* p, const Bo_00e64650* a, const Bo_00e64650* b); virtual ~GC_00e64650(); virtual void c0(); };
GC_00e64650::GC_00e64650(void* p, const Bo_00e64650* a, const Bo_00e64650* b) : m_36(p) {  m_40 = fn_00e55d80(4, a->m_205, b->m_205, 3328 / ((a->m_205 + b->m_205) * 4 + 52)); m_40->m_16.in(); m_44 = m_40->m_2; }
// as ._ZN11GC_00e64650C1EPvPK11Bo_00e64650S3_ 00e64650
