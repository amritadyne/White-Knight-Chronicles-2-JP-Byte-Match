// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e1ffec { char m_bool; hkBool_00e1ffec() {} hkBool_00e1ffec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1ffec { int m_finishing; };
struct hkThreadMemory_00e1ffec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1ffec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1ffec {  virtual ~hkBaseObject_00e1ffec() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1ffec : hkBaseObject_00e1ffec {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e1ffec() { m_referenceCount = 1; } 
    hkReferencedObject_00e1ffec(hkFinishLoadedObjectFlag_00e1ffec) {}
    virtual ~hkReferencedObject_00e1ffec() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1ffec* b = static_cast<hkReferencedObject_00e1ffec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1ffec* b = static_cast<hkReferencedObject_00e1ffec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1ffec> struct hkArray_00e1ffec { T_00e1ffec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1ffec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1ffec(hkFinishLoadedObjectFlag_00e1ffec) {}
  ~hkArray_00e1ffec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1ffec), 24); }
  T_00e1ffec& operator[](int i) { return m_data[i]; } const T_00e1ffec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1ffec* begin() { return m_data; }
  void pushBack(const T_00e1ffec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1ffec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pr_00e1ffec { int k; int p; unsigned long long v; }; struct WO_00e1ffec { u32 z[30]; hkArray_00e1ffec<Pr_00e1ffec> m_120; void s(int k, unsigned long long v); };
void WO_00e1ffec::s(int k, unsigned long long v) { for (int i = 0; i < m_120.getSize(); i++) { if (m_120[i].k == k) { m_120[i].v = v; return; } } }
// as ._ZN11WO_00e1ffec1sEiy 00e1ffec
