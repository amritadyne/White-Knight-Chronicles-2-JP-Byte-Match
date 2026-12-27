// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d390cc { char m_bool; hkBool_00d390cc() {} hkBool_00d390cc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d390cc { int m_finishing; };
struct hkThreadMemory_00d390cc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d390cc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d390cc { hkBaseObject_00d390cc() {} virtual ~hkBaseObject_00d390cc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d390cc : hkBaseObject_00d390cc {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d390cc() { m_referenceCount = 1; } hkReferencedObject_00d390cc(const hkReferencedObject_00d390cc&) { m_referenceCount = 1; }
    hkReferencedObject_00d390cc(hkFinishLoadedObjectFlag_00d390cc) {}
    virtual ~hkReferencedObject_00d390cc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d390cc* b = static_cast<hkReferencedObject_00d390cc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d390cc* b = static_cast<hkReferencedObject_00d390cc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d390cc> struct hkArray_00d390cc { T_00d390cc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d390cc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d390cc(hkFinishLoadedObjectFlag_00d390cc) {}
  ~hkArray_00d390cc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d390cc), 24); }
  T_00d390cc& operator[](int i) { return m_data[i]; } const T_00d390cc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d390cc* begin() { return m_data; }
  void pushBack(const T_00d390cc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d390cc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00d390cc : hkReferencedObject_00d390cc { void* m_w; hkOstream_00d390cc(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d390cc() __asm__("fn_00ca29f0"); hkOstream_00d390cc& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00d390cc& operator<<(unsigned s) __asm__("fn_00ca2f8c"); };
struct hkErrStream_00d390cc : hkOstream_00d390cc { hkErrStream_00d390cc(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkErrStream_00d390cc() {} virtual void e0(); };
struct hkError_00d390cc : hkReferencedObject_00d390cc { virtual int message(int t, int id, const char* d, const char* f, int l); }; extern hkError_00d390cc* g_err_01558b94;
#define HK_W(T_,ID,TXT,F,L) { char buf[512]; hkErrStream_00d390cc os(buf, 512); os << TXT; if (g_err_01558b94->message(T_, ID, buf, F, L)) { __asm__ volatile("tw 31,1,1"); } }
struct Vx_00d390cc { float x; }; struct Im_00d390cc { char z[304]; Vx_00d390cc m_v; char y[92]; int m_400; hkBool_00d390cc m_404, m_405; }; struct H_00d390cc { u32 a, b; Im_00d390cc* m_8; const Vx_00d390cc& f(); };
const Vx_00d390cc& H_00d390cc::f() { Im_00d390cc* p = m_8; if (!p->m_404) HK_W(3, 0xe0e8, "No mass properties available (" << p->m_400 << ").", "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 320) return m_8->m_v; }
// as ._ZN10H_00d390cc1fEv 00d390cc
