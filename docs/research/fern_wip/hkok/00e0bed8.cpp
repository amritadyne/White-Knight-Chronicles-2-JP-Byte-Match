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
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
template<class T> struct At { T* d; int n; int c; void pv(T t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void ps(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); const int i = n; T* e = &d[i]; n = i + 1; *e = t; } void pr(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } T& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } T& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } }; struct Ph; struct Wo; struct Bn; struct Ph { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual Bn* st(); u32 z; Wo* m_8; u32 y[3]; Bn* m_24; void ar() __asm__("fn_00c91ca4"); void fa() __asm__("fn_00e01b80"); }; struct Op { u8 m_0; Ph* m_4; }; struct OQ { void ex() __asm__("fn_00e3e358"); void e2() __asm__("fn_00e3d648"); void q(const Op& o) __asm__("fn_00e3c820"); }; struct Wo { u32 z[33]; OQ* m_132; int m_136, m_140, m_144, m_148; signed char m_152; int m_156, m_160; u32 y[24]; At<Ph*> m_260; Ph* ap(Ph* p); void ul() { if (--m_144 == 0) { const signed char s = m_152; if (m_152 == 0) { if (m_136) { m_136 = 0; m_132->ex(); } if (m_160 == 1 && m_140) { m_140 = 0; m_132->e2(); } } } } }; extern "C" void fn_00e425a4(Wo& w, Ph& p); extern "C" void fn_00e38950(Wo& w, Ph& p);
Ph* Wo::ap(Ph* p) { if (m_144 + m_148 == 0) { m_144++; { Bn* v = p->m_24; if (!v) v = p->m_24 = p->st(); } p->m_8 = this; p->ar(); m_260.pr(p); fn_00e425a4(*this, *p); fn_00e38950(*this, *p); p->fa(); ul(); return p; } Op o; o.m_0 = 13; o.m_4 = p; m_132->q(o); return 0; }
// as ._ZN2Wo2apEP2Ph 00e0bed8
