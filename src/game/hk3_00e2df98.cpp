#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { hkReferencedObject_L0() : hkBaseObject() {} template <class A0> hkReferencedObject_L0(const A0& a0) : hkBaseObject(a0) {} template <class A0, class A1> hkReferencedObject_L0(const A0& a0, const A1& a1) : hkBaseObject(a0, a1) {} template <class A0, class A1, class A2> hkReferencedObject_L0(const A0& a0, const A1& a1, const A2& a2) : hkBaseObject(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> hkReferencedObject_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3) : hkBaseObject(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> hkReferencedObject_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4) : hkBaseObject(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> hkReferencedObject_L0(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4, const A5& a5) : hkBaseObject(a0, a1, a2, a3, a4, a5) {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { hkReferencedObject_L1() : hkReferencedObject_L0() {} template <class A0> hkReferencedObject_L1(const A0& a0) : hkReferencedObject_L0(a0) {} template <class A0, class A1> hkReferencedObject_L1(const A0& a0, const A1& a1) : hkReferencedObject_L0(a0, a1) {} template <class A0, class A1, class A2> hkReferencedObject_L1(const A0& a0, const A1& a1, const A2& a2) : hkReferencedObject_L0(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> hkReferencedObject_L1(const A0& a0, const A1& a1, const A2& a2, const A3& a3) : hkReferencedObject_L0(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> hkReferencedObject_L1(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4) : hkReferencedObject_L0(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> hkReferencedObject_L1(const A0& a0, const A1& a1, const A2& a2, const A3& a3, const A4& a4, const A5& a5) : hkReferencedObject_L0(a0, a1, a2, a3, a4, a5) {} }; struct hkReferencedObject : hkReferencedObject_L1 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct En { u32 z[5]; u32 m_20; }; struct Hd { u8 z[5]; signed char m_5; const En* o() const { return (const En*)((const char*)this + m_5); } }; struct Pr { Hd* a; Hd* b; }; typedef bool (*Lt)(const Pr& a, const Pr& b); static bool stub_00e2b5c8(const Pr& a, const Pr& b) __asm__("stub_00e2b5c8") __attribute__((noinline, pure));
static __attribute__((noinline, pure)) bool stub_00e2b5c8(const Pr& a, const Pr& b) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(&a), "r"(&b)); return r; } extern "C" void fn_00e2d910(Pr* p, int d, int h, Lt lt); static inline int id(const Hd* h) { return h->o()->m_20; } static inline void sw(Hd*& a, Hd*& b) { Hd* t = a; a = b; b = t; } static inline void qs(Pr* p, int d, int h, Lt lt) { for (;;) { int j = d; int i = h; Pr s = p[(d + h) >> 1]; do { while (lt(p[j], s)) j++; while (lt(s, p[i])) i--; if (j <= i) { if (i != j) { Pr x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) fn_00e2d910(p, d, i, lt); if (j < h) { d = j; } else break; } } static inline void srt(Pr* p, int n, Lt lt) { if (n > 1) qs(p, 0, n - 1, lt); }
void f(hkArray<Pr>& a) { for (Pr* p = a.m_data, *e = a.m_size + a.m_data; p < e; p++) { if (id(p->a) > id(p->b)) sw(p->a, p->b); } srt(a.begin(), a.m_size, stub_00e2b5c8); }
// as ._Z1fR7hkArrayI2PrE 00e2df98