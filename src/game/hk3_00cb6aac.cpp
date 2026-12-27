// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb6aac { char m_bool; hkBool_00cb6aac() {} hkBool_00cb6aac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb6aac { int m_finishing; };
struct hkThreadMemory_00cb6aac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb6aac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb6aac {  virtual ~hkBaseObject_00cb6aac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb6aac : hkBaseObject_00cb6aac {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb6aac() { m_referenceCount = 1; } 
    hkReferencedObject_00cb6aac(hkFinishLoadedObjectFlag_00cb6aac) {}
    virtual ~hkReferencedObject_00cb6aac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb6aac* b = static_cast<hkReferencedObject_00cb6aac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb6aac* b = static_cast<hkReferencedObject_00cb6aac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb6aac> struct hkArray_00cb6aac { T_00cb6aac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb6aac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb6aac(hkFinishLoadedObjectFlag_00cb6aac) {}
  ~hkArray_00cb6aac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb6aac), 24); }
  T_00cb6aac& operator[](int i) { return m_data[i]; } const T_00cb6aac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb6aac* begin() { return m_data; }
  void pushBack(const T_00cb6aac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb6aac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00cb6aac : hkReferencedObject_00cb6aac { void* m_w; hkOstream_00cb6aac(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00cb6aac() __asm__("fn_00ca29f0"); hkOstream_00cb6aac& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00cb6aac& operator<<(int s) __asm__("fn_00ca3030"); }; struct hkErrStream_00cb6aac : hkOstream_00cb6aac { hkErrStream_00cb6aac(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00cb6aac : hkBaseObject_00cb6aac { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00cb6aac* g_err_01558b94; static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r4", "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } extern "C" { void* fn_00cd8bfc(); int fn_01059468(void* s, u32 q, u8* p, int d); } struct At_00cb6aac { u32 p; int t; char n[8]; }; struct Sb_00cb6aac { u32 m_0; u32 m_4; u32 m_8; u32 m_12; Sb_00cb6aac(int c); }; Sb_00cb6aac::Sb_00cb6aac(int c) { u32 q; At_00cb6aac at = { 1, 1, "hkSem" }; sc4((u32)&q, (u32)&at, 0, 50, 128); m_12 = q; sc3((u32)&m_8, 1, 0, 134); sc2(m_8, q, 136); u8 pt; const int e = fn_01059468(fn_00cd8bfc(), q, &pt, 1); if (e != 0) { char buf[512]; hkErrStream_00cb6aac os(buf, 512); os << "cellSpursAttachLv2EventQueue failed :" << e << "  unable to attach to port " << (int)pt; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Thread/Semaphore/Ps3/hkPs3SemaphoreBusyWait.cpp", 81)) { __asm__ volatile("tw 31,1,1"); } } m_4 = (u32)this; m_0 = (pt << 24) | c; }
// as ._ZN11Sb_00cb6aacC2Ei 00cb6aac
