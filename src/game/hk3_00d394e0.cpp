// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d394e0 { char m_bool; hkBool_00d394e0() {} hkBool_00d394e0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d394e0 { int m_finishing; };
struct hkThreadMemory_00d394e0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d394e0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d394e0 {  virtual ~hkBaseObject_00d394e0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d394e0 : hkBaseObject_00d394e0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d394e0() { m_referenceCount = 1; } 
    hkReferencedObject_00d394e0(hkFinishLoadedObjectFlag_00d394e0) {}
    virtual ~hkReferencedObject_00d394e0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d394e0* b = static_cast<hkReferencedObject_00d394e0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d394e0* b = static_cast<hkReferencedObject_00d394e0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d394e0> struct hkArray_00d394e0 { T_00d394e0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d394e0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d394e0(hkFinishLoadedObjectFlag_00d394e0) {}
  ~hkArray_00d394e0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d394e0), 24); }
  T_00d394e0& operator[](int i) { return m_data[i]; } const T_00d394e0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d394e0* begin() { return m_data; }
  void pushBack(const T_00d394e0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d394e0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00d394e0 : hkReferencedObject_00d394e0 { void* m_w; hkOstream_00d394e0(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d394e0() __asm__("fn_00ca29f0"); hkOstream_00d394e0& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d394e0& operator<<(int s) __asm__("fn_00ca3030"); hkOstream_00d394e0& operator<<(u32 s) __asm__("fn_00ca2f8c"); }; struct hkErrStream_00d394e0 : hkOstream_00d394e0 { hkErrStream_00d394e0(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00d394e0 { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00d394e0* g_err_01558b94; struct Mp_00d394e0 { u32 y[15]; int m_60; u32 z[80]; float m_384, m_388; u32 w[2]; u32 m_400; u8 m_404, m_405; }; struct Hu_00d394e0 { u32 z[2]; Mp_00d394e0* m_8; float gm() const; }; float Hu_00d394e0::gm() const { const Mp_00d394e0* p = m_8; if (!p->m_404) { char buf[512]; hkErrStream_00d394e0 os(buf, 512); os << "No mass properties available (" << p->m_400 << ")"; if (g_err_01558b94->message(3, 57576, buf, "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 320)) { __asm__ volatile("tw 31,1,1"); } } return m_8->m_388; }
// as ._ZNK11Hu_00d394e02gmEv 00d394e0
