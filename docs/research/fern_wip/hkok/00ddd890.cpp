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
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
enum ET { E0, E1, E2 }; struct hE { s8 v; operator ET() const { return (ET)v; } }; struct bE { u8 v; operator ET() const { return (ET)v; } bool operator==(int x) const { return v == x; } }; struct La { virtual ~La() {} virtual void l0(); };
struct La0 { u32 z8[2]; }; struct Sto : hkReferencedObject { hkArray<int> a8, a20, a32, a44, a56, a68; };
struct Sp { void* m_0; u32 z4[2]; void* m_12; bE m_16; bE m_17; u32 z20[3]; void* m_32; u32 z36; void* m_40; u32 z44[3]; };
struct MS : hkReferencedObject, La0, La { u32 z20[8]; hkArray<Sp> m_sp; u32 z64[8]; MS(hkFinishLoadedObjectFlag f) __asm__("fn_00d96528"); virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); };
struct SM : MS { hkArray<Sto*> m_st; SM(hkFinishLoadedObjectFlag f); virtual void s0(); };
SM::SM(hkFinishLoadedObjectFlag f) : MS(f), m_st(f) { if (f.m_finishing) { for (int i = 0; i < m_sp.getSize(); i++) { Sp& p = m_sp[i]; Sto& s = *m_st[i]; p.m_0 = s.a8.begin(); if (p.m_16 == 1) p.m_12 = s.a20.begin(); else p.m_12 = s.a32.begin(); if (p.m_17 == 1) p.m_32 = s.a44.begin(); else p.m_32 = s.a68.begin(); p.m_40 = s.a56.begin(); } } }

// as ._ZN2SMC2E24hkFinishLoadedObjectFlag 00ddd890
