// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd4578_00fd4578 { char m_bool; hkBool_00fd4578_00fd4578() {} hkBool_00fd4578_00fd4578(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd4578_00fd4578 { int m_finishing; };
struct hkThreadMemory_00fd4578_00fd4578 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd4578_00fd4578* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd4578_00fd4578 {  virtual ~hkBaseObject_00fd4578_00fd4578() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd4578_00fd4578 : hkBaseObject_00fd4578_00fd4578 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd4578_00fd4578() { m_referenceCount = 1; } 
    hkReferencedObject_00fd4578_00fd4578(hkFinishLoadedObjectFlag_00fd4578_00fd4578) {}
    virtual ~hkReferencedObject_00fd4578_00fd4578() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd4578_00fd4578* b = static_cast<hkReferencedObject_00fd4578_00fd4578*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd4578_00fd4578* b = static_cast<hkReferencedObject_00fd4578_00fd4578*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd4578_00fd4578> struct hkArray_00fd4578_00fd4578 { T_00fd4578_00fd4578* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd4578_00fd4578() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd4578_00fd4578(hkFinishLoadedObjectFlag_00fd4578_00fd4578) {}
  ~hkArray_00fd4578_00fd4578() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd4578_00fd4578), 24); }
  T_00fd4578_00fd4578& operator[](int i) { return m_data[i]; } const T_00fd4578_00fd4578& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd4578_00fd4578* begin() { return m_data; }
  void pushBack(const T_00fd4578_00fd4578& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd4578_00fd4578)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } struct Se_00fd4578_00fd4578 { int m_0, m_4; u32 m_8, m_12; void r(int n); }; static inline void inc(int& a, int n) { a += n; } static inline void inc2(int& a, const int& n) { a = a + n; } static inline int ad(int a, int b) { return a + b; } static inline int ad2(const int& a, const int& b) { return a + b; } static inline int mn(int a, int b) { return a > b ? b : a; }  static inline int mn2(const int& a, const int& b) { return b < a ? b : a; }
void Se_00fd4578_00fd4578::r(int n0) { int n = n0; if (sc2(m_8, 0, 102) != 0) return; if (m_4 > m_0) { m_0 = m_0 + n; if (m_0 > m_4) m_0 = m_4; for (int i = 0; i < n; i++) if (sc1(m_12, 108) != 0) break; } sc1(m_8, 104); }
// as ._ZN20Se_00fd4578_00fd45781rEi 00fd4578
