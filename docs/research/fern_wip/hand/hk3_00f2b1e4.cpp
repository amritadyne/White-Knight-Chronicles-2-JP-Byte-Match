// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f2b1e4 { char m_bool; hkBool_00f2b1e4() {} hkBool_00f2b1e4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f2b1e4 { int m_finishing; };
struct hkThreadMemory_00f2b1e4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f2b1e4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f2b1e4 {  virtual ~hkBaseObject_00f2b1e4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f2b1e4 : hkBaseObject_00f2b1e4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f2b1e4() { m_referenceCount = 1; } 
    hkReferencedObject_00f2b1e4(hkFinishLoadedObjectFlag_00f2b1e4) {}
    virtual ~hkReferencedObject_00f2b1e4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f2b1e4* b = static_cast<hkReferencedObject_00f2b1e4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f2b1e4* b = static_cast<hkReferencedObject_00f2b1e4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f2b1e4> struct hkArray_00f2b1e4 { T_00f2b1e4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f2b1e4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f2b1e4(hkFinishLoadedObjectFlag_00f2b1e4) {}
  ~hkArray_00f2b1e4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f2b1e4), 24); }
  T_00f2b1e4& operator[](int i) { return m_data[i]; } const T_00f2b1e4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f2b1e4* begin() { return m_data; }
  void pushBack(const T_00f2b1e4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f2b1e4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int ix(const hkArray_00f2b1e4<void*>& a, void* p) { for (int i = 0; i < a.m_size; i++) { if ((int)a[i] == (long)p) return i; } return -1; } static inline void rm(hkArray_00f2b1e4<void*>& a, int i) { a.m_size--; a.m_data[i] = a.m_data[a.m_size]; } extern "C" void fn_00df3ff4(void* e, void* l); struct DF_00f2b1e4 { u32 z[12]; u32 m_48; hkArray_00f2b1e4<void*> m_52; void r(void* p); };
void DF_00f2b1e4::r(void* p) { if (!p) return; hkArray_00f2b1e4<void*>& a = m_52; for (int i = 0; i < a.m_size; i++) { if (a[i] == p) { rm(a, i); break; } } fn_00df3ff4(p, &m_48); }
// as ._ZN11DF_00f2b1e41rEPv 00f2b1e4
