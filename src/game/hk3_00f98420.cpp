// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f98420 { char m_bool; hkBool_00f98420() {} hkBool_00f98420(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f98420 { int m_finishing; };
struct hkThreadMemory_00f98420 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f98420* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f98420 {  virtual ~hkBaseObject_00f98420() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f98420 : hkBaseObject_00f98420 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f98420() { m_referenceCount = 1; } 
    hkReferencedObject_00f98420(hkFinishLoadedObjectFlag_00f98420) {}
    virtual ~hkReferencedObject_00f98420() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f98420* b = static_cast<hkReferencedObject_00f98420*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f98420* b = static_cast<hkReferencedObject_00f98420*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f98420> struct hkArray_00f98420 { T_00f98420* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f98420() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f98420(hkFinishLoadedObjectFlag_00f98420) {}
  ~hkArray_00f98420() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f98420), 24); }
  T_00f98420& operator[](int i) { return m_data[i]; } const T_00f98420& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f98420* begin() { return m_data; }
  void pushBack(const T_00f98420& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f98420)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline float mn(float a, float b) { return (float)__fsel(b - a, a, b); } static inline float mx(float a, float b) { return (float)__fsel(a - b, a, b); }
float f_00f98420(const hkArray_00f98420<float>& a) { float m = -3.40282e+38f; for (int i = 0; i < a.getSize(); i++) m = mx(m, a[i]); return m; }
// as ._Z10f_00f98420RK16hkArray_00f98420IfE 00f98420
