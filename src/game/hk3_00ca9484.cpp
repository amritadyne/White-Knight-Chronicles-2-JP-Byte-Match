// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca9484 { char m_bool; hkBool_00ca9484() {} hkBool_00ca9484(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca9484 { int m_finishing; };
struct hkThreadMemory_00ca9484 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca9484* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca9484 {  virtual ~hkBaseObject_00ca9484() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca9484 : hkBaseObject_00ca9484 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca9484() { m_referenceCount = 1; } 
    hkReferencedObject_00ca9484(hkFinishLoadedObjectFlag_00ca9484) {}
    virtual ~hkReferencedObject_00ca9484() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca9484* b = static_cast<hkReferencedObject_00ca9484*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca9484* b = static_cast<hkReferencedObject_00ca9484*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca9484> struct hkArray_00ca9484 { T_00ca9484* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca9484() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca9484(hkFinishLoadedObjectFlag_00ca9484) {}
  ~hkArray_00ca9484() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca9484), 24); }
  T_00ca9484& operator[](int i) { return m_data[i]; } const T_00ca9484& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca9484* begin() { return m_data; }
  void pushBack(const T_00ca9484& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca9484)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fh_00ca9484; extern "C" { int fn_00bcc0f0(const void* b, u32 s, u32 n, Fh_00ca9484* f); int fn_00bcc100(Fh_00ca9484* f); } struct SW_00ca9484 { u32 z[2]; Fh_00ca9484* m_8; hkBool_00ca9484 m_12; void cl() { if (m_8 && m_12) fn_00bcc100(m_8); m_8 = 0; } int w(const void* b, int n); };
int SW_00ca9484::w(const void* b, int n) { int r = 0; if (m_8) { r = fn_00bcc0f0(b, 1, n, m_8); if (r <= 0) cl(); } return r; }
// as ._ZN11SW_00ca94841wEPKvi 00ca9484
