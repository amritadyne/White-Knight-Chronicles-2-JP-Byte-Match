// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d3bf0c { char m_bool; hkBool_00d3bf0c() {} hkBool_00d3bf0c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d3bf0c { int m_finishing; };
struct hkThreadMemory_00d3bf0c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d3bf0c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d3bf0c {  virtual ~hkBaseObject_00d3bf0c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d3bf0c : hkBaseObject_00d3bf0c {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d3bf0c() : m_referenceCount(1) {} hkReferencedObject_00d3bf0c(const hkReferencedObject_00d3bf0c&) { m_referenceCount = 1; }
    hkReferencedObject_00d3bf0c(hkFinishLoadedObjectFlag_00d3bf0c) {}
    virtual ~hkReferencedObject_00d3bf0c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d3bf0c* b = static_cast<hkReferencedObject_00d3bf0c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d3bf0c* b = static_cast<hkReferencedObject_00d3bf0c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d3bf0c> struct hkArray_00d3bf0c { T_00d3bf0c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d3bf0c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d3bf0c(hkFinishLoadedObjectFlag_00d3bf0c) {}
  ~hkArray_00d3bf0c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d3bf0c), 24); }
  T_00d3bf0c& operator[](int i) { return m_data[i]; } const T_00d3bf0c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d3bf0c* begin() { return m_data; }
  void pushBack(const T_00d3bf0c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d3bf0c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00d3bf0c : hkReferencedObject_00d3bf0c { void* m_w; hkOstream_00d3bf0c(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d3bf0c() __asm__("fn_00ca29f0"); hkOstream_00d3bf0c& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d3bf0c& operator<<(unsigned s) __asm__("fn_00ca2f8c"); };
struct hkErrStream_00d3bf0c : hkOstream_00d3bf0c { hkErrStream_00d3bf0c(char* b, int n) __asm__("fn_00c9ace8");  virtual void e0(); };
struct hkError_00d3bf0c : hkReferencedObject_00d3bf0c { virtual int message(int t, int id, const char* d, const char* f, int l); }; extern hkError_00d3bf0c* g_err_01558b94;
#define HK_W(T_,ID,TXT,F,L) { char buf[512]; hkErrStream_00d3bf0c os(buf, 512); os << TXT; if (g_err_01558b94->message(T_, ID, buf, F, L)) { __asm__ volatile("tw 31,1,1"); } }
struct Ed_00d3bf0c { char z[56]; int m_i; }; struct Im_00d3bf0c { char z[400]; int m_400; hkBool_00d3bf0c m_404, m_405; }; struct H_00d3bf0c { u32 a, b; Im_00d3bf0c* m_8; int f(const Ed_00d3bf0c& e); };
int H_00d3bf0c::f(const Ed_00d3bf0c& e) { Im_00d3bf0c* p = m_8; if (!p->m_405) HK_W(3, 0xe0e7, "No index available (" << p->m_400 << ").", "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 314) return e.m_i; }
// as ._ZN10H_00d3bf0c1fERK11Ed_00d3bf0c 00d3bf0c
