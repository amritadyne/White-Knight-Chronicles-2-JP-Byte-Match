// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5721c { char m_bool; hkBool_00f5721c() {} hkBool_00f5721c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5721c { int m_finishing; };
struct hkThreadMemory_00f5721c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5721c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5721c { hkBaseObject_00f5721c() { }  hkBaseObject_00f5721c(int) {} virtual ~hkBaseObject_00f5721c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5721c : hkBaseObject_00f5721c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f5721c() { m_referenceCount = 1; } 
    hkReferencedObject_00f5721c(hkFinishLoadedObjectFlag_00f5721c) {}
    virtual ~hkReferencedObject_00f5721c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5721c* b = static_cast<hkReferencedObject_00f5721c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5721c* b = static_cast<hkReferencedObject_00f5721c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5721c> struct hkArray_00f5721c { T_00f5721c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5721c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5721c(hkFinishLoadedObjectFlag_00f5721c) {}
  ~hkArray_00f5721c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5721c), 24); }
  T_00f5721c& operator[](int i) { return m_data[i]; } const T_00f5721c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5721c* begin() { return m_data; }
  void pushBack(const T_00f5721c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5721c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct St_00f5721c { float m_0; u32 z[2]; u8 y; hkBool_00f5721c m_13; signed char m_14; hkBool_00f5721c m_15; float m_16; }; struct VT_00f5721c { u32 z[2]; float m_8, m_12, m_16, m_20; u32 y[2]; int m_32; void u(float d, const void* i, St_00f5721c& s) const; };
void VT_00f5721c::u(float d, const void*, St_00f5721c& s) const { float& t = s.m_16; hkBool_00f5721c& q = s.m_15; s.m_16 -= d; if (q && s.m_16 <= 0.0f) q = false; if (!s.m_13) { if (s.m_0 < m_8 && s.m_14 > 0) { s.m_14--; s.m_16 = m_20; q = true; } if (s.m_0 > m_12 && s.m_14 + 1 < m_32) { s.m_14++; s.m_16 = m_20; q = true; } } }
// as ._ZNK11VT_00f5721c1uEfPKvR11St_00f5721c 00f5721c
