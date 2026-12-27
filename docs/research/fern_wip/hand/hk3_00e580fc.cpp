// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e580fc { char m_bool; hkBool_00e580fc() {} hkBool_00e580fc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e580fc { int m_finishing; };
struct hkThreadMemory_00e580fc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e580fc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e580fc {  virtual ~hkBaseObject_00e580fc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e580fc : hkBaseObject_00e580fc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e580fc() { m_referenceCount = 1; } 
    hkReferencedObject_00e580fc(hkFinishLoadedObjectFlag_00e580fc) {}
    virtual ~hkReferencedObject_00e580fc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e580fc* b = static_cast<hkReferencedObject_00e580fc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e580fc* b = static_cast<hkReferencedObject_00e580fc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e580fc> struct hkArray_00e580fc { T_00e580fc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e580fc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e580fc(hkFinishLoadedObjectFlag_00e580fc) {}
  ~hkArray_00e580fc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e580fc), 24); }
  T_00e580fc& operator[](int i) { return m_data[i]; } const T_00e580fc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e580fc* begin() { return m_data; }
  void pushBack(const T_00e580fc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e580fc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" int fn_00c8bfa4(float f); struct PC_00e580fc { u32 z[8]; hkArray_00e580fc<V4> m_32; hkArray_00e580fc<float> m_44; __attribute__((always_inline)) float fw_g(float t) const; };
inline float PC_00e580fc::fw_g(float t)  const { int i = fn_00c8bfa4(t); const int n = m_32.getSize() - 1; float d; if (i >= n) { i = n; d = m_44[i] - m_44[i - 1]; } else { i = i < 0 ? 0 : i; d = m_44[i + 1] - m_44[i]; } return m_44[i] + d * (t - (float)i); }
float f_00e580fc(const PC_00e580fc* self, float t) { return (self)->fw_g(t); }
// as ._Z10f_00e580fcPK11PC_00e580fcf 00e580fc
