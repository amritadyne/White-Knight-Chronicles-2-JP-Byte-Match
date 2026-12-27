// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d3c2d8 { char m_bool; hkBool_00d3c2d8() {} hkBool_00d3c2d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d3c2d8 { int m_finishing; };
struct hkThreadMemory_00d3c2d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d3c2d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d3c2d8 {  virtual ~hkBaseObject_00d3c2d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d3c2d8 : hkBaseObject_00d3c2d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d3c2d8() { m_referenceCount = 1; } 
    hkReferencedObject_00d3c2d8(hkFinishLoadedObjectFlag_00d3c2d8) {}
    virtual ~hkReferencedObject_00d3c2d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d3c2d8* b = static_cast<hkReferencedObject_00d3c2d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d3c2d8* b = static_cast<hkReferencedObject_00d3c2d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d3c2d8> struct hkArray_00d3c2d8 { T_00d3c2d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d3c2d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d3c2d8(hkFinishLoadedObjectFlag_00d3c2d8) {}
  ~hkArray_00d3c2d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d3c2d8), 24); }
  T_00d3c2d8& operator[](int i) { return m_data[i]; } const T_00d3c2d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d3c2d8* begin() { return m_data; }
  void pushBack(const T_00d3c2d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d3c2d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d3c2d8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct hkOstream_00d3c2d8 : hkReferencedObject_00d3c2d8 { void* m_w; hkOstream_00d3c2d8(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d3c2d8() __asm__("fn_00ca29f0"); hkOstream_00d3c2d8& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d3c2d8& operator<<(u32 s) __asm__("fn_00ca2f8c"); }; struct hkErrStream_00d3c2d8 : hkOstream_00d3c2d8 { hkErrStream_00d3c2d8(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00d3c2d8 : hkBaseObject_00d3c2d8 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00d3c2d8* g_err_01558b94; extern const char q3[] __asm__("lbl_01215238"); struct Vx_00d3c2d8 { u32 a[4]; }; struct Im_00d3c2d8 { u32 z[14]; Vx_00d3c2d8* m_56; u32 y[85]; u32 m_400; hkBool_00d3c2d8 m_404, m_405; }; struct CH_00d3c2d8 { u32 z[2]; Im_00d3c2d8* m_8; Vx_00d3c2d8* vi(int i) const; };
Vx_00d3c2d8* CH_00d3c2d8::vi(int i) const { Im_00d3c2d8& h = *m_8; if (!(h.m_405.m_bool)) { char buf[512]; hkErrStream_00d3c2d8 os(buf, 512); os << "No index available (" << h.m_400 << q3; if (g_err_01558b94->message(3, 57575, buf, "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 314)) { __asm__ volatile("tw 31,1,1"); } } return &m_8->m_56[i]; }
// as ._ZNK11CH_00d3c2d82viEi 00d3c2d8
