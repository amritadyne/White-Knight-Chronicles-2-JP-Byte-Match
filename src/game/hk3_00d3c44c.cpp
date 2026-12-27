// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d3c44c { char m_bool; hkBool_00d3c44c() {} hkBool_00d3c44c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d3c44c { int m_finishing; };
struct hkThreadMemory_00d3c44c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d3c44c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d3c44c {  virtual ~hkBaseObject_00d3c44c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d3c44c : hkBaseObject_00d3c44c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d3c44c() { m_referenceCount = 1; } 
    hkReferencedObject_00d3c44c(hkFinishLoadedObjectFlag_00d3c44c) {}
    virtual ~hkReferencedObject_00d3c44c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d3c44c* b = static_cast<hkReferencedObject_00d3c44c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d3c44c* b = static_cast<hkReferencedObject_00d3c44c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d3c44c> struct hkArray_00d3c44c { T_00d3c44c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d3c44c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d3c44c(hkFinishLoadedObjectFlag_00d3c44c) {}
  ~hkArray_00d3c44c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d3c44c), 24); }
  T_00d3c44c& operator[](int i) { return m_data[i]; } const T_00d3c44c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d3c44c* begin() { return m_data; }
  void pushBack(const T_00d3c44c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d3c44c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00d3c44c : hkReferencedObject_00d3c44c { void* m_w; hkOstream_00d3c44c(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d3c44c() __asm__("fn_00ca29f0"); hkOstream_00d3c44c& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d3c44c& operator<<(int s) __asm__("fn_00ca3030"); hkOstream_00d3c44c& operator<<(u32 s) __asm__("fn_00ca2f8c"); }; struct hkErrStream_00d3c44c : hkOstream_00d3c44c { hkErrStream_00d3c44c(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00d3c44c { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00d3c44c* g_err_01558b94; struct Mp_00d3c44c { u32 y[15]; int m_60; u32 z[80]; float m_384, m_388; u32 w[2]; u32 m_400; u8 m_404, m_405; }; struct Hu_00d3c44c { u32 z[2]; Mp_00d3c44c* m_8; int gm() const; }; int Hu_00d3c44c::gm() const { const Mp_00d3c44c* p = m_8; if (!p->m_405) { char buf[512]; hkErrStream_00d3c44c os(buf, 512); os << "No index available (" << p->m_400 << ")"; if (g_err_01558b94->message(3, 57575, buf, "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 314)) { __asm__ volatile("tw 31,1,1"); } } return m_8->m_60; }
// as ._ZNK11Hu_00d3c44c2gmEv 00d3c44c
