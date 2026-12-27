// flags: -O3 -fno-strict-aliasing -fno-exceptions
// The statement order follows hkmapbase in momusdigital/fnv_decomp (CC0).
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb86e0 { char m_bool; hkBool_00cb86e0() {} hkBool_00cb86e0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb86e0 { int m_finishing; };
struct hkThreadMemory_00cb86e0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb86e0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb86e0 {  virtual ~hkBaseObject_00cb86e0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb86e0 : hkBaseObject_00cb86e0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb86e0() { m_referenceCount = 1; } 
    hkReferencedObject_00cb86e0(hkFinishLoadedObjectFlag_00cb86e0) {}
    virtual ~hkReferencedObject_00cb86e0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb86e0* b = static_cast<hkReferencedObject_00cb86e0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb86e0* b = static_cast<hkReferencedObject_00cb86e0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb86e0> struct hkArray_00cb86e0 { T_00cb86e0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb86e0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb86e0(hkFinishLoadedObjectFlag_00cb86e0) {}
  ~hkArray_00cb86e0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb86e0), 24); }
  T_00cb86e0& operator[](int i) { return m_data[i]; } const T_00cb86e0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb86e0* begin() { return m_data; }
  void pushBack(const T_00cb86e0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb86e0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cb86e0 { struct E_00cb86e0 { u64 k, v; }; E_00cb86e0* m_0; int m_4; int m_8; void rm(u32 i); }; static inline bool ok(u64 k) { return k != (u64)-1; } static inline u32 hs(u64 k, int m) { return (((u32)k >> 4) * 0x9e3779b1U) & m; } void Mp_00cb86e0::rm(u32 i) { m_4--; m_0[i].k = (u64)-1; u32 lo = (i + m_8) & m_8; while (ok(m_0[lo].k)) lo = (lo + m_8) & m_8; lo = (lo + 1) & m_8; u32 e = i; for (i = (i + 1) & m_8; ok(m_0[i].k); i = (i + 1) & m_8) { const u32 h = hs(m_0[i].k, m_8); if (i >= lo && h > e) continue; else if (i < e && (h > e || h <= i)) continue; else if (h > e && h < lo) continue; m_0[e].k = m_0[i].k; m_0[e].v = ((E_00cb86e0*)((char*)m_0 + i * sizeof(E_00cb86e0)))->v; m_0[i].k = (u64)-1; e = i; } }
// as ._ZN11Mp_00cb86e02rmEj 00cb86e0
