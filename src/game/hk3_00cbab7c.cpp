// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cbab7c { char m_bool; hkBool_00cbab7c() {} hkBool_00cbab7c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cbab7c { int m_finishing; };
struct hkThreadMemory_00cbab7c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cbab7c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cbab7c {  virtual ~hkBaseObject_00cbab7c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cbab7c : hkBaseObject_00cbab7c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cbab7c() { m_referenceCount = 1; } 
    hkReferencedObject_00cbab7c(hkFinishLoadedObjectFlag_00cbab7c) {}
    virtual ~hkReferencedObject_00cbab7c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cbab7c* b = static_cast<hkReferencedObject_00cbab7c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cbab7c* b = static_cast<hkReferencedObject_00cbab7c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cbab7c> struct hkArray_00cbab7c { T_00cbab7c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cbab7c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cbab7c(hkFinishLoadedObjectFlag_00cbab7c) {}
  ~hkArray_00cbab7c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cbab7c), 24); }
  T_00cbab7c& operator[](int i) { return m_data[i]; } const T_00cbab7c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cbab7c* begin() { return m_data; }
  void pushBack(const T_00cbab7c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cbab7c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00cbab7c { u32 z; const Cl_00cbab7c* pa() const __asm__("fn_00c92980"); int n() const __asm__("fn_00c92b90"); }; extern const Cl_00cbab7c g_st __asm__("lbl_01557424"); extern const Cl_00cbab7c* g_sp __asm__("lbl_01557424");
hkBool_00cbab7c f_00cbab7c(const Cl_00cbab7c* c) { const Cl_00cbab7c* s = &g_st; const Cl_00cbab7c* p = c; while (p != 0 && p != s) { if (p->n() > 0) return true; p = p->pa(); } return false; }
// as ._Z10f_00cbab7cPK11Cl_00cbab7c 00cbab7c
