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
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
struct Sh { u32 z[3]; u32 m_12; }; struct Co { Sh* m_0; }; struct Cp; struct Ev { Cp* a; Co* b; int m_8; Ev(Cp* p, Co* c) : a(p), b(c), m_8(0) {} }; struct Li { virtual void ad(Ev& e); }; struct Ag; struct In; typedef Ag* (*Cf)(const Co& a, const Co& b, const In& i, void* m); struct Fe { Cf f0; void* f1; void* f2; void* f3; void* f4; }; struct Ds { u8 z[416]; u8 m_416[64][32]; Fe m_2464[228]; u32 m_7024; const Fe& ge(u32 a, u32 b) const { return m_2464[m_416[a][b]]; } }; struct In { Ds* m_0; u32 z[19]; u32 m_80; u32 y[31]; u32* m_208; u32 x[10]; }; struct Wd { u32 z[29]; In* m_116; }; struct Dt { Ag* a; Co* b; }; struct Ax { Dt* m_data; int m_size; int m_c; Dt& ex() { if (m_size == (m_c & 0x3fffffff)) gr(8); return m_data[m_size++]; } void gr(int n) __asm__("._ZN11A0_00c866201rEi"); }; struct Cp : hkReferencedObject { Wd* m_8; u32 z; Co m_16; u32 y[29]; hkArray<Li*> m_136; u32 x[47]; Ax m_336; hkBool m_348; void ad(Co* c); }; static inline Ag* na(const Co& a, const Co& b, const In& i, void* m) { Cf f = i.m_0->ge(a.m_0->m_12, b.m_0->m_12).f0; return f(a, b, i, m); } void Cp::ad(Co* c) { if (!c->m_0) return; { Ev e(this, c); hkArray<Li*>& a = m_136; for (int i = a.m_size - 1; i >= 0; i--) { Li* l = a[i]; if (l) l->ad(e); } if (e.m_8) return; } Dt& d = m_336.ex(); { In in = *m_8->m_116; in.m_80 = 0; in.m_208 = &in.m_0->m_7024; d.a = na(m_16, *c, in, 0); d.b = c; } m_348 = true; }
// as ._ZN2Cp2adEP2Co 00e6b8a0