// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c98920_00c98920 { char m_bool; hkBool_00c98920_00c98920() {} hkBool_00c98920_00c98920(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c98920_00c98920 { int m_finishing; };
struct hkThreadMemory_00c98920_00c98920 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c98920_00c98920* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c98920_00c98920 {  virtual ~hkBaseObject_00c98920_00c98920() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c98920_00c98920 : hkBaseObject_00c98920_00c98920 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00c98920_00c98920() : m_referenceCount(1) {} 
    hkReferencedObject_00c98920_00c98920(hkFinishLoadedObjectFlag_00c98920_00c98920) {}
    virtual ~hkReferencedObject_00c98920_00c98920() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c98920_00c98920* b = static_cast<hkReferencedObject_00c98920_00c98920*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c98920_00c98920* b = static_cast<hkReferencedObject_00c98920_00c98920*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c98920_00c98920> struct hkArray_00c98920_00c98920 { T_00c98920_00c98920* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c98920_00c98920() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c98920_00c98920(hkFinishLoadedObjectFlag_00c98920_00c98920) {}
  ~hkArray_00c98920_00c98920() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c98920_00c98920), 24); }
  T_00c98920_00c98920& operator[](int i) { return m_data[i]; } const T_00c98920_00c98920& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c98920_00c98920* begin() { return m_data; }
  void pushBack(const T_00c98920_00c98920& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c98920_00c98920)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void* fn_00cd8bfc(); int fn_01059288(void* s, u8 p); } struct G4_00c98920_00c98920 { void* m_0[4]; }; struct Me_00c98920_00c98920 : hkBaseObject_00c98920_00c98920 {  virtual void fr(void** p, int n, int sz, int cl); }; struct hkT2_00c98920_00c98920 { u32 p_[44]; int m_176[17]; }; struct hkOstream_00c98920_00c98920 : hkReferencedObject_00c98920_00c98920 { void* m_w; hkOstream_00c98920_00c98920(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00c98920_00c98920() __asm__("fn_00ca29f0"); hkOstream_00c98920_00c98920& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00c98920_00c98920& operator<<(u32 s) __asm__("fn_00ca2f8c"); hkOstream_00c98920_00c98920& operator<<(int s) __asm__("fn_00ca3030"); }; struct hkErrStream_00c98920_00c98920 : hkOstream_00c98920_00c98920 { hkErrStream_00c98920_00c98920(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00c98920_00c98920 : hkBaseObject_00c98920_00c98920 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00c98920_00c98920* g_err_01558b94; static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r4", "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } extern "C" { void fn_00cd8bf0(void* c); int fn_0105af68(u64* id, void (*f)(u64), u64 arg, int prio, u32 ss, u64 fl, const char* n); void fn_00c972c8(u64); } extern int g_01557290; extern int g_01557a4c; struct Th_00c98920_00c98920 { int m_0; u32 m_4; u32 m_8, m_12; void* m_16[15][4]; }; struct T2_00c98920_00c98920 { void* m_0[16][4]; }; extern Th_00c98920_00c98920 g_01557a80[]; struct At_00c98920_00c98920 { u32 p; int t; char n[8]; }; struct hkSpuUtil_00c98920_00c98920 : hkReferencedObject_00c98920_00c98920 { u32 m_8, m_12; bool m_16; Me_00c98920_00c98920* m_20; u32 m_24, m_28; u64 m_32; Th_00c98920_00c98920* m_40; void operator delete(void* p) { TM->deallocateChunk(p, (u16)((hkReferencedObject_00c98920_00c98920*)p)->m_memSizeAndFlags, 13); } hkSpuUtil_00c98920_00c98920(void* c); virtual ~hkSpuUtil_00c98920_00c98920(); int nb(int i, void** b); }; hkSpuUtil_00c98920_00c98920::~hkSpuUtil_00c98920_00c98920() { if (m_16) { const int e = fn_01059288(fn_00cd8bfc(), m_40->m_4); if (e != 0) { char buf[512]; hkErrStream_00c98920_00c98920 os(buf, 512); os << "cellSpursDetachLv2EventQueue failed: " << e << ", hkSpuUtil_00c98920_00c98920 unable to detach from port " << m_40->m_4; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 220)) { __asm__ volatile("tw 31,1,1"); } } m_16 = false; } u32 po; u64 rt; { sc3((u32)&po, 1, 0xdead78, 134); sc2(po, m_24, 136); sc4(po, 0, 0, 0, 138); sc1(po, 137); sc1(po, 135); } { sc2(m_32, (u32)&rt, 44); } sc2(m_24, 0, 129); for (int i = 0; i < 17; i++) { Th_00c98920_00c98920& t = m_40[i]; T2_00c98920_00c98920& t2 = (T2_00c98920_00c98920&)t; if (t.m_0 != 0) { const int sz = ((hkT2_00c98920_00c98920*)TM)->m_176[i]; const int m = (t.m_0 >> 7) | ((t.m_0 & 255) << 8); void* b[60]; int c = 0; G4_00c98920_00c98920* g = (G4_00c98920_00c98920*)&t; for (int j = 1; j < 16; j++) { if (m & (1 << j)) { for (int k = 0; k < 4; k++) { void* q = g[j].m_0[k]; if (!q) break; b[c++] = q; } } } t.m_0 = 0; m_20->fr(b, c, sz, 1); } } g_01557a4c = 0; }
// as ._ZN27hkSpuUtil_00c98920_00c98920D1Ev 00c98920
// as ._ZN27hkSpuUtil_00c98920_00c98920D0Ev 00c98920
