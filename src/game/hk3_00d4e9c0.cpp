// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d4e9c0 { char m_bool; hkBool_00d4e9c0() {} hkBool_00d4e9c0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d4e9c0 { int m_finishing; };
struct hkThreadMemory_00d4e9c0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d4e9c0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d4e9c0 {  virtual ~hkBaseObject_00d4e9c0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d4e9c0 : hkBaseObject_00d4e9c0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d4e9c0() { m_referenceCount = 1; } 
    hkReferencedObject_00d4e9c0(hkFinishLoadedObjectFlag_00d4e9c0) {}
    virtual ~hkReferencedObject_00d4e9c0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d4e9c0* b = static_cast<hkReferencedObject_00d4e9c0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d4e9c0* b = static_cast<hkReferencedObject_00d4e9c0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d4e9c0> struct hkArray_00d4e9c0 { T_00d4e9c0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d4e9c0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d4e9c0(hkFinishLoadedObjectFlag_00d4e9c0) {}
  ~hkArray_00d4e9c0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d4e9c0), 24); }
  T_00d4e9c0& operator[](int i) { return m_data[i]; } const T_00d4e9c0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d4e9c0* begin() { return m_data; }
  void pushBack(const T_00d4e9c0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d4e9c0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d4e9c0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct X1_00d4e9c0 { int a, b, c; u16 d; }; struct X2_00d4e9c0 { X1_00d4e9c0 h; u32 z[44]; hkV_00d4e9c0 m_192; }; struct XW_00d4e9c0 { u32 z[2]; X2_00d4e9c0* m_8; int a(void* x, void* y, const hkV_00d4e9c0& v, const X1_00d4e9c0& c); }; extern "C" int fn_00d45638(X2_00d4e9c0* p, void* x, void* y, int a, int b);
int XW_00d4e9c0::a(void* x, void* y, const hkV_00d4e9c0& v, const X1_00d4e9c0& c) { m_8->h = c; m_8->m_192 = v; return fn_00d45638(m_8, x, y, 1, 0); }
// as ._ZN11XW_00d4e9c01aEPvS0_RK12hkV_00d4e9c0RK11X1_00d4e9c0 00d4e9c0
