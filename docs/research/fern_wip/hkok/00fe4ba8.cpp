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
struct Bv { bool bad() const { return mi[0] > mx[0]; } u32 mi[3]; u8 a[4]; u32 mx[3]; u32 b; }; struct Co { u32 z[4]; s8 m_off; u8 z1[7]; u8 m_type; u8 z2[7]; Bv m_b; void* own() const { return (char*)this + m_off; } };
struct Ab { V4 a, b; }; struct Ent; struct WO { u32 z[29]; void* m_116; }; struct Ph : hkReferencedObject { virtual void p0(); virtual void p1(); virtual void p2(); virtual void calc(Ab& a); };
extern "C" { void fn_01057814(Ph* p, Ab& a); void fn_01057824(void* s, Ent** e, int n); } struct Me : hkReferencedObject { virtual void m0(); };
struct MD : Me { const hkArray<const Co*>* m_c; MD(const hkArray<const Co*>& c, WO* w); virtual void m1(); };
MD::MD(const hkArray<const Co*>& c, WO* w) : m_c(&c) { if (w) { for (int i = 0; i < m_c->m_size; i++) { const Co* k = (*m_c)[i]; if (k->m_b.bad()) { if (k->m_type == 1) { Ent* e = (Ent*)k->own(); fn_01057824(w->m_116, &e, 1); } else { Ph* p = (Ph*)k->own(); Ab a; p->calc(a); fn_01057814(p, a); } } } } }
// as ._ZN2MDC1ERK7hkArrayIPK2CoEP2WO 00fe4ba8
// as ._ZN2MDC2ERK7hkArrayIPK2CoEP2WO 00fe4d28
