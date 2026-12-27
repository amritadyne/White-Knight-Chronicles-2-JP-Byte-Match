// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d2203c { char m_bool; hkBool_00d2203c() {} hkBool_00d2203c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d2203c { int m_finishing; };
struct hkThreadMemory_00d2203c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d2203c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d2203c {  virtual ~hkBaseObject_00d2203c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d2203c : hkBaseObject_00d2203c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d2203c() { m_referenceCount = 1; } 
    hkReferencedObject_00d2203c(hkFinishLoadedObjectFlag_00d2203c) {}
    virtual ~hkReferencedObject_00d2203c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d2203c* b = static_cast<hkReferencedObject_00d2203c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d2203c* b = static_cast<hkReferencedObject_00d2203c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d2203c> struct hkArray_00d2203c { T_00d2203c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d2203c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d2203c(hkFinishLoadedObjectFlag_00d2203c) {}
  ~hkArray_00d2203c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d2203c), 24); }
  T_00d2203c& operator[](int i) { return m_data[i]; } const T_00d2203c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d2203c* begin() { return m_data; }
  void pushBack(const T_00d2203c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d2203c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" int fn_00c872e8(const char* a, const char* b); struct Pr_00d2203c { const char* k; void* v; }; struct NM_00d2203c { hkArray_00d2203c<Pr_00d2203c> m_0; int ix(const char* k) const { for (int i = 0; i < m_0.getSize(); i++) if (fn_00c872e8(m_0[i].k, k) == 0) return i; return -1; } void* g(const char* k) const; };
void* NM_00d2203c::g(const char* k) const { const int i = ix(k); if (i != -1) return m_0[i].v; return 0; }
// as ._ZNK11NM_00d2203c1gEPKc 00d2203c
