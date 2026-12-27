// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f56964 { char m_bool; hkBool_00f56964() {} hkBool_00f56964(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f56964 { int m_finishing; };
struct hkThreadMemory_00f56964 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f56964* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f56964 {  virtual ~hkBaseObject_00f56964() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f56964 : hkBaseObject_00f56964 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f56964() { m_referenceCount = 1; } 
    hkReferencedObject_00f56964(hkFinishLoadedObjectFlag_00f56964) {}
    virtual ~hkReferencedObject_00f56964() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f56964* b = static_cast<hkReferencedObject_00f56964*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f56964* b = static_cast<hkReferencedObject_00f56964*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f56964> struct hkArray_00f56964 { T_00f56964* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f56964() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f56964(hkFinishLoadedObjectFlag_00f56964) {}
  ~hkArray_00f56964() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f56964), 24); }
  T_00f56964& operator[](int i) { return m_data[i]; } const T_00f56964& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f56964* begin() { return m_data; }
  void pushBack(const T_00f56964& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f56964)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ou_00f56964 { float m_0; float* m_4; }; struct DS_00f56964 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void c(float, void*, void*, Ou_00f56964& o); u32 z[3]; hkArray_00f56964<hkBool_00f56964> m_16; void u(float a, void* b, void* c, Ou_00f56964& o); };
void DS_00f56964::u(float a, void* b, void* c_, Ou_00f56964& o) { c(a, b, c_, o); for (int i = 0; i < m_16.getSize(); i++) { if (m_16[i]) o.m_4[i] = o.m_0; else o.m_4[i] = 0.0f; } }
// as ._ZN11DS_00f569641uEfPvS0_R11Ou_00f56964 00f56964
