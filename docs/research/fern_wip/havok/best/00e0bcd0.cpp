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
template<class T> struct At { T* d; int n; int c; void pv(T t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void ps(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); const int i = n; T* e = &d[i]; n = i + 1; *e = t; } void pr(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } T& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } T& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } }; struct Ph; struct Wo; struct Bn; struct Ph { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual Bn* st(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void da(); u16 m_4, m_6; Wo* m_8; u32 y[3]; Bn* m_24; void ar() __asm__("fn_00c91ca4"); void fa() __asm__("fn_00e01b80"); }; struct Op { u8 m_0; Ph* m_4; }; struct OQ { void ex() __asm__("fn_00e3e358"); void e2() __asm__("fn_00e3d648"); void q(const Op& o) __asm__("fn_00e3c820"); }; struct Wo { u32 z[33]; OQ* m_132; int m_136, m_140, m_144, m_148; signed char m_152; int m_156, m_160; u32 y[24]; At<Ph*> m_260; void rp(Ph* p); void ul() { if (--m_144 == 0) { const signed char s = m_152; if (m_152 == 0) { if (m_136) { m_132->ex();  } if (m_160 == 1 && m_140) { m_140 = s; m_132->e2(); } } } } }; extern "C" void fn_00e425a4(Wo& w, Ph& p); extern "C" void fn_00e37830(Wo& w, Ph& p); extern "C" void fn_00e01ef8(Ph& p); extern "C" void fn_00e4223c(Wo& w, Ph& p); extern "C" void fn_00c922e8(Ph* p); static inline int ix(const At<Ph*>& a, Ph* p) { for (int i = 0; i < a.n; i++) if (a.d[i] == p) return i; return -1; } static inline void rx(At<Ph*>& a, int i) { a.n--; a.d[i] = a.d[a.n]; }
void Wo::rp(Ph* p) { if (m_144 + m_148 != 0) { Op o; o.m_0 = 14; o.m_4 = p; m_132->q(o); return; } m_144++; fn_00e37830(*this, *p); fn_00e01ef8(*p); fn_00e4223c(*this, *p); rx(m_260, ix(m_260, p)); p->m_8 = 0; if (p->m_4 == 0) p->da(); fn_00c922e8(p); ul(); }
// as ._ZN2Wo2rpEP2Ph 00e0bcd0
