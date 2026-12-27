// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd4360 { char m_bool; hkBool_00fd4360() {} hkBool_00fd4360(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd4360 { int m_finishing; };
struct hkThreadMemory_00fd4360 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd4360* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd4360 { hkBaseObject_00fd4360() { }  hkBaseObject_00fd4360(int) {} virtual ~hkBaseObject_00fd4360() ; virtual void __first_virtual(); };
struct hkReferencedObject_00fd4360 : hkBaseObject_00fd4360 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd4360() { m_referenceCount = 1; } hkReferencedObject_00fd4360(const hkReferencedObject_00fd4360&) { m_referenceCount = 1; }
    hkReferencedObject_00fd4360(hkFinishLoadedObjectFlag_00fd4360) {}
    virtual ~hkReferencedObject_00fd4360() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd4360* b = static_cast<hkReferencedObject_00fd4360*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd4360* b = static_cast<hkReferencedObject_00fd4360*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd4360> struct hkArray_00fd4360 { T_00fd4360* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd4360() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd4360(hkFinishLoadedObjectFlag_00fd4360) {}
  ~hkArray_00fd4360() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd4360), 24); }
  T_00fd4360& operator[](int i) { return m_data[i]; } const T_00fd4360& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd4360* begin() { return m_data; }
  void pushBack(const T_00fd4360& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd4360)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r4", "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r5", "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc3(u64 a0, u64 a1, u64 a2, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(n) : : "r6", "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } struct Ma_00fd4360 { u32 p, r, s, a; u64 k; int f; u32 pd; char n[8]; }; struct Ca_00fd4360 { u32 s; int f; u64 k; char n[8]; }; static inline void mi(Ma_00fd4360& a) { a.r = 32; a.a = 8192; a.n[0] = 0; a.p = 2; a.s = 512; a.k = 0; a.f = 0; } static inline void ci(Ca_00fd4360& a) { a.s = 512; a.k = 0; a.f = 0; a.n[0] = 0; } struct Se_00fd4360 { int m_0, m_4; u32 m_8, m_12; Se_00fd4360(int i, int n); }; Se_00fd4360::Se_00fd4360(int i, int n) { if (n <= 0 || n < i) return; Ma_00fd4360 a; mi(a); if (sc2((u32)&m_8, (u32)&a, 100) != 0) return; Ca_00fd4360 c; ci(c); if (sc3((u32)&m_12, m_8, (u32)&c, 105) != 0) { sc1(m_8, 101); return; } m_0 = i; m_4 = n; }
// as ._ZN11Se_00fd4360C1Eii 00fd4360
