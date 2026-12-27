// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c924ac { char m_bool; hkBool_00c924ac() {} hkBool_00c924ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c924ac { int m_finishing; };
struct hkThreadMemory_00c924ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c924ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c924ac {  virtual ~hkBaseObject_00c924ac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c924ac : hkBaseObject_00c924ac {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c924ac() { m_referenceCount = 1; } 
    hkReferencedObject_00c924ac(hkFinishLoadedObjectFlag_00c924ac) {}
    virtual ~hkReferencedObject_00c924ac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c924ac* b = static_cast<hkReferencedObject_00c924ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c924ac* b = static_cast<hkReferencedObject_00c924ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c924ac> struct hkArray_00c924ac { T_00c924ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c924ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c924ac(hkFinishLoadedObjectFlag_00c924ac) {}
  ~hkArray_00c924ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c924ac), 24); }
  T_00c924ac& operator[](int i) { return m_data[i]; } const T_00c924ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c924ac* begin() { return m_data; }
  void pushBack(const T_00c924ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c924ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; } extern "C" { long long fn_00cb70b0(); void fn_0105af08(u32*, u64); int fn_01057a88(void*); } struct Lk_00c924ac { u32 a; int m_4; long long m_8; }; struct L1_00c924ac { u32 z[3]; int m_12; u32 y[2]; Lk_00c924ac m_24; u32 m_40;  }; extern L1_00c924ac* g_01557414[]; extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec"))); 
void f_00c924ac() { L1_00c924ac* m = g_01557414[0]; if (tls_00c924ac_0 == 0x23DF4554) { m->m_12++; } else { Lk_00c924ac& l = m->m_24; long long t = fn_00cb70b0(); if (l.m_8 == t) l.m_4++; else { fn_0105af08(&m->m_40, 0); while (fn_01057a88(&l)) sc1(1, 141); l.m_8 = t; l.m_4 = 1; } m->m_12 = 1; tls_00c924ac_0 = 0x23DF4554; } }
// as ._Z10f_00c924acv 00c924ac
