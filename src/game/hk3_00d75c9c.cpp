// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d75c9c { char m_bool; hkBool_00d75c9c() {} hkBool_00d75c9c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d75c9c { int m_finishing; };
struct hkThreadMemory_00d75c9c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d75c9c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d75c9c {  virtual ~hkBaseObject_00d75c9c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d75c9c : hkBaseObject_00d75c9c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d75c9c() { m_referenceCount = 1; } 
    hkReferencedObject_00d75c9c(hkFinishLoadedObjectFlag_00d75c9c) {}
    virtual ~hkReferencedObject_00d75c9c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d75c9c* b = static_cast<hkReferencedObject_00d75c9c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d75c9c* b = static_cast<hkReferencedObject_00d75c9c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d75c9c> struct hkArray_00d75c9c { T_00d75c9c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d75c9c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d75c9c(hkFinishLoadedObjectFlag_00d75c9c) {}
  ~hkArray_00d75c9c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d75c9c), 24); }
  T_00d75c9c& operator[](int i) { return m_data[i]; } const T_00d75c9c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d75c9c* begin() { return m_data; }
  void pushBack(const T_00d75c9c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d75c9c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
int f_00d75c9c(int t, int n) { switch (t) { case 1: return n; case 2: return n * 2; case 3: return n * 3; case 4: return n + 2; } return 0; }
// as ._Z10f_00d75c9cii 00d75c9c
