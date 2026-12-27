// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fcdb4c { char m_bool; hkBool_00fcdb4c() {} hkBool_00fcdb4c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fcdb4c { int m_finishing; };
struct hkThreadMemory_00fcdb4c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fcdb4c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fcdb4c {  virtual ~hkBaseObject_00fcdb4c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fcdb4c : hkBaseObject_00fcdb4c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fcdb4c() { m_referenceCount = 1; } 
    hkReferencedObject_00fcdb4c(hkFinishLoadedObjectFlag_00fcdb4c) {}
    virtual ~hkReferencedObject_00fcdb4c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fcdb4c* b = static_cast<hkReferencedObject_00fcdb4c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fcdb4c* b = static_cast<hkReferencedObject_00fcdb4c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fcdb4c> struct hkArray_00fcdb4c { T_00fcdb4c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fcdb4c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fcdb4c(hkFinishLoadedObjectFlag_00fcdb4c) {}
  ~hkArray_00fcdb4c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fcdb4c), 24); }
  T_00fcdb4c& operator[](int i) { return m_data[i]; } const T_00fcdb4c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fcdb4c* begin() { return m_data; }
  void pushBack(const T_00fcdb4c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fcdb4c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" int fn_01057644(u32 a, u32 b); struct Mp_00fcdb4c { u32* d; int n; int m; hkBool_00fcdb4c ok() const; };
hkBool_00fcdb4c Mp_00fcdb4c::ok() const { for (int i = 0; i <= m; i++) { if (d[i] != (u32)-1) { const u32 k = d[i]; const u32 v = d[m + 1 + i]; int j = k & m; while (d[j] != k || fn_01057644(v, d[m + 1 + j]) != 0) j = (j + 1) & m; } } return true; }
// as ._ZNK11Mp_00fcdb4c2okEv 00fcdb4c
