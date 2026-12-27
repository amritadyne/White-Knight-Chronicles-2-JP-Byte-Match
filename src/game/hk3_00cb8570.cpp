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
struct hkBool_00cb8570 { char m_bool; hkBool_00cb8570() {} hkBool_00cb8570(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb8570 { int m_finishing; };
struct hkThreadMemory_00cb8570 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb8570* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb8570 {  virtual ~hkBaseObject_00cb8570() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb8570 : hkBaseObject_00cb8570 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb8570() { m_referenceCount = 1; } 
    hkReferencedObject_00cb8570(hkFinishLoadedObjectFlag_00cb8570) {}
    virtual ~hkReferencedObject_00cb8570() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb8570* b = static_cast<hkReferencedObject_00cb8570*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb8570* b = static_cast<hkReferencedObject_00cb8570*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb8570> struct hkArray_00cb8570 { T_00cb8570* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb8570() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb8570(hkFinishLoadedObjectFlag_00cb8570) {}
  ~hkArray_00cb8570() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb8570), 24); }
  T_00cb8570& operator[](int i) { return m_data[i]; } const T_00cb8570& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb8570* begin() { return m_data; }
  void pushBack(const T_00cb8570& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb8570)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cb8570 { struct E_00cb8570 { u32 k, v; }; E_00cb8570* m_0; int m_4; int m_8; void rm(u32 i); }; static inline bool ok(u32 k) { return k != (u32)-1; } static inline u32 hs(u32 k, int m) { return (((u32)k >> 4) * 0x9e3779b1U) & m; } void Mp_00cb8570::rm(u32 i) { m_4--; m_0[i].k = (u32)-1; u32 lo = (i + m_8) & m_8; while (ok(m_0[lo].k)) lo = (lo + m_8) & m_8; lo = (lo + 1) & m_8; for (int j = (i + 1) & m_8; ok(m_0[j].k); j = (j + 1) & m_8) { const u32 h = hs(m_0[j].k, m_8); if (j >= lo && h > i) continue; else if (j < i && (h > i || h <= j)) continue; else if (h > i && h < lo) continue; m_0[i].k = m_0[j].k; (m_0 + i)->v = ((E_00cb8570*)((char*)m_0 + j * sizeof(E_00cb8570)))->v; m_0[j].k = (u32)-1; i = j; } }
// as ._ZN11Mp_00cb85702rmEj 00cb8570
