// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb6708 { char m_bool; hkBool_00cb6708() {} hkBool_00cb6708(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb6708 { int m_finishing; };
struct hkThreadMemory_00cb6708 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb6708* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb6708 { hkBaseObject_00cb6708() { }  hkBaseObject_00cb6708(u32) {} virtual ~hkBaseObject_00cb6708() ; virtual void __first_virtual(); };
struct hkReferencedObject_00cb6708 : hkBaseObject_00cb6708 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb6708() { m_referenceCount = 1; } hkReferencedObject_00cb6708(const hkReferencedObject_00cb6708&) { m_referenceCount = 1; }
    hkReferencedObject_00cb6708(hkFinishLoadedObjectFlag_00cb6708) {}
    virtual ~hkReferencedObject_00cb6708() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb6708* b = static_cast<hkReferencedObject_00cb6708*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb6708* b = static_cast<hkReferencedObject_00cb6708*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb6708> struct hkArray_00cb6708 { T_00cb6708* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb6708() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb6708(hkFinishLoadedObjectFlag_00cb6708) {}
  ~hkArray_00cb6708() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb6708), 24); }
  T_00cb6708& operator[](int i) { return m_data[i]; } const T_00cb6708& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb6708* begin() { return m_data; }
  void pushBack(const T_00cb6708& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb6708)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int sc4(u64 a0, u64 a1, u64 a2, u64 a3, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 p2 __asm__("5") = a2; register u64 p3 __asm__("6") = a3; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(p2), "+r"(p3), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline u32 lw(volatile u32* p) { u32 r; __asm__ volatile ("lwarx %0,%y1" : "=r"(r) : "Z"(*p)); return r; } static inline int stw(volatile u32* p, u32 v) { int r; __asm__ volatile ("stwcx. %2,%y1\n\tmfocrf %0,0x80" : "=r"(r), "=Z"(*p) : "r"(v)); return (r & 0x20000000) ; } struct Sb_00cb6708 { u32 m_0; volatile u32* m_4; u32 m_8; void rl(int n); }; void Sb_00cb6708::rl(int n) { int k; u32 w; u32 v; do { v = lw(m_4); if ((v & 0xffff) > 1000) __asm__ volatile ("tw 31,1,1"); k = (v >> 16) & 0xff; if ((int)k > n) k = n; w = (v + n) - (k << 16); } while (!stw(m_4, w)); if ((int)k > 1) __asm__ volatile ("tw 31,1,1"); while (k--) sc4(m_8, 0, 0, 0, 138); }
// as ._ZN11Sb_00cb67082rlEi 00cb6708
