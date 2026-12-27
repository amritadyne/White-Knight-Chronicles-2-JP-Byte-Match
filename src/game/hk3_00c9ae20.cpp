// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9ae20 { char m_bool; hkBool_00c9ae20() {} hkBool_00c9ae20(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9ae20 { int m_finishing; };
struct hkThreadMemory_00c9ae20 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9ae20* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9ae20 {  virtual ~hkBaseObject_00c9ae20() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c9ae20 : hkBaseObject_00c9ae20 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c9ae20() { m_referenceCount = 1; } 
    hkReferencedObject_00c9ae20(hkFinishLoadedObjectFlag_00c9ae20) {}
    virtual ~hkReferencedObject_00c9ae20() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9ae20* b = static_cast<hkReferencedObject_00c9ae20*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9ae20* b = static_cast<hkReferencedObject_00c9ae20*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9ae20> struct hkArray_00c9ae20 { T_00c9ae20* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9ae20() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9ae20(hkFinishLoadedObjectFlag_00c9ae20) {}
  ~hkArray_00c9ae20() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9ae20), 24); }
  T_00c9ae20& operator[](int i) { return m_data[i]; } const T_00c9ae20& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9ae20* begin() { return m_data; }
  void pushBack(const T_00c9ae20& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9ae20)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rt_00c9ae20; struct hkOstream_00c9ae20 : hkReferencedObject_00c9ae20 { void* m_w; hkOstream_00c9ae20(void* w) __asm__("fn_00ca22d8"); virtual ~hkOstream_00c9ae20() __asm__("fn_00ca29f0"); hkOstream_00c9ae20& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct Wr_00c9ae20 : hkReferencedObject_00c9ae20 { u32 z[6]; Wr_00c9ae20(void* b, int n, bool k) __asm__("fn_00ca8334"); void ar() __asm__("fn_00c91500"); }; struct hkErrStream_00c9ae20 : hkOstream_00c9ae20 { hkErrStream_00c9ae20(void* b, int n) : hkOstream_00c9ae20(0) { Wr_00c9ae20* w = new ((char*)b + n - 32) Wr_00c9ae20(b, n - 32, 1); m_w = w; w->ar(); } virtual void e0(); }; struct Er_00c9ae20 : hkBaseObject_00c9ae20 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00c9ae20* g_err_01558b94; 
void f_00c9ae20(const char* s) { char buf[512]; hkErrStream_00c9ae20 os(buf, 512); os << s; if (g_err_01558b94->message(3, 0x2636fe25, buf, "System/Error/hkError.cpp", 38)) { __asm__ volatile("tw 31,1,1"); } }
// as ._Z10f_00c9ae20PKc 00c9ae20
