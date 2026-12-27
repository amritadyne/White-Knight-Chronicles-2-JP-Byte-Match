// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c983b8 { char m_bool; hkBool_00c983b8() {} hkBool_00c983b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c983b8 { int m_finishing; };
struct hkThreadMemory_00c983b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c983b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c983b8 {  virtual ~hkBaseObject_00c983b8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c983b8 : hkBaseObject_00c983b8 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00c983b8() { m_referenceCount = 1; } hkReferencedObject_00c983b8(const hkReferencedObject_00c983b8&) { m_referenceCount = 1; }
    hkReferencedObject_00c983b8(hkFinishLoadedObjectFlag_00c983b8) {}
    virtual ~hkReferencedObject_00c983b8() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c983b8* b = static_cast<hkReferencedObject_00c983b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c983b8* b = static_cast<hkReferencedObject_00c983b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c983b8> struct hkArray_00c983b8 { T_00c983b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c983b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c983b8(hkFinishLoadedObjectFlag_00c983b8) {}
  ~hkArray_00c983b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c983b8), 24); }
  T_00c983b8& operator[](int i) { return m_data[i]; } const T_00c983b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c983b8* begin() { return m_data; }
  void pushBack(const T_00c983b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c983b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00c983b8 : hkReferencedObject_00c983b8 { void* m_w; hkOstream_00c983b8(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00c983b8() __asm__("fn_00ca29f0"); hkOstream_00c983b8& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00c983b8& operator<<(int s) __asm__("fn_00ca3030"); }; struct hkErrStream_00c983b8 : hkOstream_00c983b8 { hkErrStream_00c983b8(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00c983b8 : hkBaseObject_00c983b8 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00c983b8* g_err_01558b94; static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } extern "C" { void fn_00cd8bf0(void* c); int fn_0105af68(u64* id, void (*f)(u64), u64 arg, int prio, u32 ss, u64 fl, const char* n); void fn_00c972c8(u64); } extern int g_01557290; extern int g_01557a4c; struct Th_00c983b8 { u32 a; int m_4; u32 z[62]; }; extern Th_00c983b8 g_01557a80[]; struct At_00c983b8 { u32 p; int t; char n[8]; }; struct hkSpuUtil_00c983b8 : hkReferencedObject_00c983b8 { u32 m_8, m_12; bool m_16; int m_20; u32 m_24, m_28; u64 m_32; Th_00c983b8* m_40; hkSpuUtil_00c983b8(void* c); virtual ~hkSpuUtil_00c983b8(); }; static inline void nm(char* d, const char* s) { __builtin_memcpy(d, s, 8); } hkSpuUtil_00c983b8::hkSpuUtil_00c983b8(void* c) { fn_00cd8bf0(c); m_20 = g_01557290; m_40 = g_01557a80; g_01557a4c = 1; At_00c983b8 at = { 1, 1, "memserv" }; { int e = sc4((u32)&m_24, (u32)&at, 0, 10, 128); if (e != 0) { char buf[512]; hkErrStream_00c983b8 os(buf, 512); os << "sys_event_queue_create failed :" << e; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 175)) { __asm__ volatile("tw 31,1,1"); } } } { int e = fn_0105af68(&m_32, fn_00c972c8, (u32)this, 80, 0x10000, 1, "hkSpuUtil Helper"); if (e != 0) { { char buf[512]; hkErrStream_00c983b8 os(buf, 512); os << "sys_ppu_thread_create failed :" << e; if (g_err_01558b94->message(3, 0xc37d7b21, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 186)) { __asm__ volatile("tw 31,1,1"); } } } } m_16 = false; }
// as ._ZN18hkSpuUtil_00c983b8C2EPv 00c983b8
