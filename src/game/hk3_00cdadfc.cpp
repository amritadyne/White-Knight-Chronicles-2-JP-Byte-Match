// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdadfc_00cdadfc { char m_bool; hkBool_00cdadfc_00cdadfc() {} hkBool_00cdadfc_00cdadfc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdadfc_00cdadfc { int m_finishing; };
struct hkThreadMemory_00cdadfc_00cdadfc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdadfc_00cdadfc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdadfc_00cdadfc {  virtual ~hkBaseObject_00cdadfc_00cdadfc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdadfc_00cdadfc : hkBaseObject_00cdadfc_00cdadfc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cdadfc_00cdadfc() { m_referenceCount = 1; } 
    hkReferencedObject_00cdadfc_00cdadfc(hkFinishLoadedObjectFlag_00cdadfc_00cdadfc) {}
    virtual ~hkReferencedObject_00cdadfc_00cdadfc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdadfc_00cdadfc* b = static_cast<hkReferencedObject_00cdadfc_00cdadfc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdadfc_00cdadfc* b = static_cast<hkReferencedObject_00cdadfc_00cdadfc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdadfc_00cdadfc> struct hkArray_00cdadfc_00cdadfc { T_00cdadfc_00cdadfc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdadfc_00cdadfc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdadfc_00cdadfc(hkFinishLoadedObjectFlag_00cdadfc_00cdadfc) {}
  ~hkArray_00cdadfc_00cdadfc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdadfc_00cdadfc), 24); }
  T_00cdadfc_00cdadfc& operator[](int i) { return m_data[i]; } const T_00cdadfc_00cdadfc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdadfc_00cdadfc* begin() { return m_data; }
  void pushBack(const T_00cdadfc_00cdadfc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdadfc_00cdadfc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int ix(const hkArray_00cdadfc_00cdadfc<void*>& a, void* p) { for (int i = 0; i < a.m_size; i++) { if ((int)a[i] == (long)p) return i; } return -1; } static inline void rm(hkArray_00cdadfc_00cdadfc<void*>& a, int i) { a.m_size--; a[i] = a[a.m_size]; } extern "C" void fn_00df3ff4(void* e, void* l); struct DF_00cdadfc_00cdadfc { u32 z[13]; hkArray_00cdadfc_00cdadfc<void*> m_52; void r(void* p); };
void DF_00cdadfc_00cdadfc::r(void* p) { hkArray_00cdadfc_00cdadfc<void*>& a = m_52; for (int i = 0; i < a.m_size; i++) { if (a[i] == p) { rm(a, i); TM->freeStack(p); return; } } }
// as ._ZN20DF_00cdadfc_00cdadfc1rEPv 00cdadfc
