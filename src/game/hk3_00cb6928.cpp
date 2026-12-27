// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb6928 { char m_bool; hkBool_00cb6928() {} hkBool_00cb6928(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb6928 { int m_finishing; };
struct hkThreadMemory_00cb6928 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb6928* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb6928 { hkBaseObject_00cb6928() {} virtual ~hkBaseObject_00cb6928() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb6928 : hkBaseObject_00cb6928 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00cb6928() { m_referenceCount = 1; } 
    hkReferencedObject_00cb6928(hkFinishLoadedObjectFlag_00cb6928) {}
    virtual ~hkReferencedObject_00cb6928() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb6928* b = static_cast<hkReferencedObject_00cb6928*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb6928* b = static_cast<hkReferencedObject_00cb6928*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb6928> struct hkArray_00cb6928 { T_00cb6928* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb6928() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb6928(hkFinishLoadedObjectFlag_00cb6928) {}
  ~hkArray_00cb6928() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb6928), 24); }
  T_00cb6928& operator[](int i) { return m_data[i]; } const T_00cb6928& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb6928* begin() { return m_data; }
  void pushBack(const T_00cb6928& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb6928)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
#include <ppu_intrinsics.h>

static inline int s1(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int s2(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct hkOstream_00cb6928 : hkReferencedObject_00cb6928 { void* m_w; hkOstream_00cb6928(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00cb6928() __asm__("fn_00ca29f0"); hkOstream_00cb6928& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00cb6928& operator<<(int s) __asm__("fn_00ca3030"); };
struct hkErrStream_00cb6928 : hkOstream_00cb6928 { hkErrStream_00cb6928(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); };
struct Er_00cb6928 : hkBaseObject_00cb6928 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00cb6928* g_err_01558b94;
extern "C" void* fn_00cd8bfc(); extern "C" int fn_01059288(void* s, u8 p);
struct BW_00cb6928 { u8 m_p; u32 m_4; u32 m_8; u32 m_12; ~BW_00cb6928(); };
BW_00cb6928::~BW_00cb6928() { int p = m_p; int e = fn_01059288(fn_00cd8bfc(), p); if (e) { char buf[512]; hkErrStream_00cb6928 os(buf, 512); os << "cellSpursDetachLv2EventQueue failed: " << e << ", hkSpuUtil unable to detach from port " << (int)p; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Thread/Semaphore/Ps3/hkPs3SemaphoreBusyWait.cpp", 102)) { __asm__ volatile("tw 31,1,1"); } } s1(m_8, 137); s1(m_8, 135); s2(m_12, 0, 129); }
// as ._ZN11BW_00cb6928D1Ev 00cb6928
// as ._ZN11BW_00cb6928D2Ev 00cb6cc8
