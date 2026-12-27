// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void* fn_00cd8bfc(); int fn_01059288(void* s, u8 p); } struct G4 { void* m_0[4]; }; struct Me : hkBaseObject {  virtual void fr(void** p, int n, int sz, int cl); }; struct hkT2 { u32 p_[44]; int m_176[17]; }; struct hkOstream : hkReferencedObject { void* m_w; hkOstream(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream() __asm__("fn_00ca29f0"); hkOstream& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream& operator<<(u32 s) __asm__("fn_00ca2f8c"); hkOstream& operator<<(int s) __asm__("fn_00ca3030"); }; struct hkErrStream : hkOstream { hkErrStream(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er : hkBaseObject { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94; static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r4", "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } extern "C" { void fn_00cd8bf0(void* c); int fn_0105af68(u64* id, void (*f)(u64), u64 arg, int prio, u32 ss, u64 fl, const char* n); void fn_00c972c8(u64); } extern int g_01557290; extern int g_01557a4c; struct Th { int m_0; u32 m_4; u32 m_8, m_12; void* m_16[15][4]; }; struct T2 { void* m_0[16][4]; }; extern Th g_01557a80[]; struct At { u32 p; int t; char n[8]; }; struct hkSpuUtil : hkReferencedObject { u32 m_8, m_12; bool m_16; Me* m_20; u32 m_24, m_28; u64 m_32; Th* m_40; hkSpuUtil(void* c); virtual ~hkSpuUtil(); int nb(int i, void** b); }; hkSpuUtil::~hkSpuUtil() { if (m_16) { const int e = fn_01059288(fn_00cd8bfc(), m_40->m_4); if (e != 0) { char buf[512]; hkErrStream os(buf, 512); os << "cellSpursDetachLv2EventQueue failed: " << e << ", hkSpuUtil unable to detach from port " << m_40->m_4; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 220)) { __asm__ volatile("tw 31,1,1"); } } m_16 = false; } u32 po; u64 rt; { sc3((u32)&po, 1, 0xdead78, 134); sc2(po, m_24, 136); sc4(po, 0, 0, 0, 138); sc1(po, 137); sc1(po, 135); } { sc2(m_32, (u32)&rt, 44); } sc2(m_24, 0, 129); for (int i = 0; i < 17; i++) { Th& t = m_40[i]; T2& t2 = (T2&)t; if (t.m_0 != 0) { const int sz = ((hkT2*)TM)->m_176[i]; const int m = (t.m_0 >> 7) | ((t.m_0 & 255) << 8); void* b[60]; int c = 0; G4* g = (G4*)&t; for (int j = 1; j < 16; j++) { if (m & (1 << j)) { for (int k = 0; k < 4; k++) { void* q = g[j].m_0[k]; if (!q) break; b[c++] = q; } } } t.m_0 = 0; m_20->fr(b, c, sz, 1); } } g_01557a4c = 0; }
// as ._ZN9hkSpuUtilD2Ev 00c98cc0