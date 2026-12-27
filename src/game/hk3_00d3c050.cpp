// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d3c050 { char m_bool; hkBool_00d3c050() {} hkBool_00d3c050(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d3c050 { int m_finishing; };
struct hkThreadMemory_00d3c050 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d3c050* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d3c050 { hkBaseObject_00d3c050() { }  hkBaseObject_00d3c050(int) {} virtual ~hkBaseObject_00d3c050() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d3c050 : hkBaseObject_00d3c050 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d3c050() { m_referenceCount = 1; } 
    hkReferencedObject_00d3c050(hkFinishLoadedObjectFlag_00d3c050) {}
    virtual ~hkReferencedObject_00d3c050() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d3c050* b = static_cast<hkReferencedObject_00d3c050*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d3c050* b = static_cast<hkReferencedObject_00d3c050*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d3c050> struct hkArray_00d3c050 { T_00d3c050* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d3c050() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d3c050(hkFinishLoadedObjectFlag_00d3c050) {}
  ~hkArray_00d3c050() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d3c050), 24); }
  T_00d3c050& operator[](int i) { return m_data[i]; } const T_00d3c050& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d3c050* begin() { return m_data; }
  void pushBack(const T_00d3c050& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d3c050)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00d3c050 : hkReferencedObject_00d3c050 { void* m_w; hkOstream_00d3c050(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d3c050() __asm__("fn_00ca29f0"); hkOstream_00d3c050& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d3c050& operator<<(unsigned s) __asm__("fn_00ca2f8c"); };
struct hkErrStream_00d3c050 : hkOstream_00d3c050 { hkErrStream_00d3c050(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkErrStream_00d3c050() {} virtual void e0(); };
struct hkError_00d3c050 : hkReferencedObject_00d3c050 { virtual int message(int t, int id, const char* d, const char* f, int l); }; extern hkError_00d3c050* g_err_01558b94;
#define HK_W(T_,ID,TXT,F,L) { char buf[512]; hkErrStream_00d3c050 os(buf, 512); os << TXT; if (g_err_01558b94->message(T_, ID, buf, F, L)) { __asm__ volatile("tw 31,1,1"); } }
struct Ed_00d3c050 { char z[68]; int m_i; }; struct Im_00d3c050 { char z[400]; int m_400; hkBool_00d3c050 m_404, m_405; }; struct H_00d3c050 { u32 a, b; Im_00d3c050* m_8; int f(const Ed_00d3c050& e); };
int H_00d3c050::f(const Ed_00d3c050& e) { Im_00d3c050* p = m_8; if (!p->m_405) HK_W(3, 0xe0e7, "No index available (" << p->m_400 << ").", "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 314) return e.m_i; }
// as ._ZN10H_00d3c0501fERK11Ed_00d3c050 00d3c050
