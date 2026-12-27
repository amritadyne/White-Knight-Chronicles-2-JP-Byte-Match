// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd3808 { char m_bool; hkBool_00dd3808() {} hkBool_00dd3808(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd3808 { int m_finishing; };
struct hkThreadMemory_00dd3808 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd3808* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd3808 { hkBaseObject_00dd3808() { }  hkBaseObject_00dd3808(int) {} virtual ~hkBaseObject_00dd3808() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd3808 : hkBaseObject_00dd3808 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd3808() : m_referenceCount(1) {} 
    hkReferencedObject_00dd3808(hkFinishLoadedObjectFlag_00dd3808) {}
    virtual ~hkReferencedObject_00dd3808() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd3808* b = static_cast<hkReferencedObject_00dd3808*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd3808* b = static_cast<hkReferencedObject_00dd3808*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd3808> struct hkArray_00dd3808 { T_00dd3808* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd3808() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd3808(hkFinishLoadedObjectFlag_00dd3808) {}
  ~hkArray_00dd3808() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd3808), 24); }
  T_00dd3808& operator[](int i) { return m_data[i]; } const T_00dd3808& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd3808* begin() { return m_data; }
  void pushBack(const T_00dd3808& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd3808)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00c922e8(void* p); struct CL_00dd3808 { u32 z[12]; hkArray_00dd3808<void*> m_a; void r(void* p); }; static inline int ix(const hkArray_00dd3808<void*>& a, void*  e) { const int n = a.getSize(); for (int i = 0; i < n; i++) { if ((void*)a[i] == (void*)e) return i; } return -1; } static inline void rm(hkArray_00dd3808<void*>& a, int i) { const int n = --a.m_size; a.m_data[i] = a.m_data[n]; }
void CL_00dd3808::r(void* p) { hkArray_00dd3808<void*>& a = m_a; int j = -1; for (int i = 0; i < a.m_size; i++) { if ((void*)a[i] == (void*)p) { j = i; break; } } rm(a, j); fn_00c922e8(p); }
// as ._ZN11CL_00dd38081rEPv 00dd3808
