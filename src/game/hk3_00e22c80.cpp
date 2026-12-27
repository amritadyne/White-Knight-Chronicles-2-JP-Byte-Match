// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e22c80 { char m_bool; hkBool_00e22c80() {} hkBool_00e22c80(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e22c80 { int m_finishing; };
struct hkThreadMemory_00e22c80 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e22c80* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e22c80 { hkBaseObject_00e22c80() { }  hkBaseObject_00e22c80(int) {} virtual ~hkBaseObject_00e22c80() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e22c80 : hkBaseObject_00e22c80 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e22c80() : m_referenceCount(1) {} 
    hkReferencedObject_00e22c80(hkFinishLoadedObjectFlag_00e22c80) {}
    virtual ~hkReferencedObject_00e22c80() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e22c80* b = static_cast<hkReferencedObject_00e22c80*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e22c80* b = static_cast<hkReferencedObject_00e22c80*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e22c80> struct hkArray_00e22c80 { T_00e22c80* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e22c80() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e22c80(hkFinishLoadedObjectFlag_00e22c80) {}
  ~hkArray_00e22c80() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e22c80), 24); }
  T_00e22c80& operator[](int i) { return m_data[i]; } const T_00e22c80& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e22c80* begin() { return m_data; }
  void pushBack(const T_00e22c80& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e22c80)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SM_00e22c80 : hkReferencedObject_00e22c80 { u32 z[4]; float m_24, m_28, m_32, m_36; float t(); };
static inline float ab(float a) { return __fabsf(a); } static inline float mn(float a, float b) { return (float)__fsel(a - b, b, a); }
float SM_00e22c80::t() {  if (m_32 != -1.0f) { if (ab(m_32 - m_24) < m_36) m_32 = m_24; } if (m_32 == -1.0f) return m_24; return mn(m_24, m_32); }
// as ._ZN11SM_00e22c801tEv 00e22c80
