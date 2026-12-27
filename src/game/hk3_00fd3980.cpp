// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd3980 { char m_bool; hkBool_00fd3980() {} hkBool_00fd3980(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd3980 { int m_finishing; };
struct hkThreadMemory_00fd3980 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd3980* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd3980 {  virtual ~hkBaseObject_00fd3980() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd3980 : hkBaseObject_00fd3980 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd3980() { m_referenceCount = 1; } 
    hkReferencedObject_00fd3980(hkFinishLoadedObjectFlag_00fd3980) {}
    virtual ~hkReferencedObject_00fd3980() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd3980* b = static_cast<hkReferencedObject_00fd3980*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd3980* b = static_cast<hkReferencedObject_00fd3980*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd3980> struct hkArray_00fd3980 { T_00fd3980* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd3980() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd3980(hkFinishLoadedObjectFlag_00fd3980) {}
  ~hkArray_00fd3980() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd3980), 24); }
  T_00fd3980& operator[](int i) { return m_data[i]; } const T_00fd3980& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd3980* begin() { return m_data; }
  void pushBack(const T_00fd3980& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd3980)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TI_00fd3980 { u32 a; void (*m_4)(void*, int); void fi(void* p) const { if (m_4) m_4(p, 1); } }; struct Mp_00fd3980 { u32 g(const char* n, u32 d) const __asm__("fn_00fcde80"); }; struct TR_00fd3980 : hkReferencedObject_00fd3980 { Mp_00fd3980 m_8; const TI_00fd3980* gt(const char* n) const { if (u32 v = m_8.g(n, 0)) return (const TI_00fd3980*)v; return 0; } const TI_00fd3980* f(void* p, const char* n) const; };
const TI_00fd3980* TR_00fd3980::f(void* p, const char* n) const { const TI_00fd3980* t = gt(n); if (t) t->fi(p); return t; }
// as ._ZNK11TR_00fd39801fEPvPKc 00fd3980
