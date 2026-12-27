// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9800c { char m_bool; hkBool_00c9800c() {} hkBool_00c9800c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9800c { int m_finishing; };
struct hkThreadMemory_00c9800c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9800c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9800c {  virtual ~hkBaseObject_00c9800c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c9800c : hkBaseObject_00c9800c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c9800c() { m_referenceCount = 1; } 
    hkReferencedObject_00c9800c(hkFinishLoadedObjectFlag_00c9800c) {}
    virtual ~hkReferencedObject_00c9800c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9800c* b = static_cast<hkReferencedObject_00c9800c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9800c* b = static_cast<hkReferencedObject_00c9800c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9800c> struct hkArray_00c9800c { T_00c9800c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9800c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9800c(hkFinishLoadedObjectFlag_00c9800c) {}
  ~hkArray_00c9800c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9800c), 24); }
  T_00c9800c& operator[](int i) { return m_data[i]; } const T_00c9800c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9800c* begin() { return m_data; }
  void pushBack(const T_00c9800c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9800c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00c9800c : hkReferencedObject_00c9800c { void* m_w; hkOstream_00c9800c(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00c9800c() __asm__("fn_00ca29f0"); hkOstream_00c9800c& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00c9800c& operator<<(int s) __asm__("fn_00ca3030"); hkOstream_00c9800c& operator<<(u32 s) __asm__("fn_00ca2f8c"); }; struct hkErrStream_00c9800c : hkOstream_00c9800c { hkErrStream_00c9800c(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00c9800c { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00c9800c* g_err_01558b94; extern "C" { void* fn_00cd8bfc(); int fn_01059288(void* s, u8 p); } struct Th_00c9800c { u32 a; u32 m_4; }; struct Su_00c9800c { u32 z[4]; bool m_16; u32 y[5]; Th_00c9800c* m_40; void dt(); }; void Su_00c9800c::dt() { const int e = fn_01059288(fn_00cd8bfc(), (u8)m_40->m_4); if (e) { char buf[512]; hkErrStream_00c9800c os(buf, 512); os << "cellSpursDetachLv2EventQueue failed: " << e << ", hkSpuUtil unable to detach from port " << m_40->m_4; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 220)) { __asm__ volatile("tw 31,1,1"); } } m_16 = false; }
// as ._ZN11Su_00c9800c2dtEv 00c9800c
