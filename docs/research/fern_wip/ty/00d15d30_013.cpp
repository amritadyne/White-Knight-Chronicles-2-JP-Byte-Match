// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d15d30 { char m_bool; hkBool_00d15d30() {} hkBool_00d15d30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d15d30 { int m_finishing; };
struct hkThreadMemory_00d15d30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d15d30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d15d30 { hkBaseObject_00d15d30() { }  hkBaseObject_00d15d30(int) {} virtual ~hkBaseObject_00d15d30() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d15d30 : hkBaseObject_00d15d30 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d15d30() { m_referenceCount = 1; } 
    hkReferencedObject_00d15d30(hkFinishLoadedObjectFlag_00d15d30) {}
    virtual ~hkReferencedObject_00d15d30() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d15d30* b = static_cast<hkReferencedObject_00d15d30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d15d30* b = static_cast<hkReferencedObject_00d15d30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d15d30> struct hkArray_00d15d30 { T_00d15d30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d15d30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d15d30(hkFinishLoadedObjectFlag_00d15d30) {}
  ~hkArray_00d15d30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d15d30), 24); }
  T_00d15d30& operator[](int i) { return m_data[i]; } const T_00d15d30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d15d30* begin() { return m_data; }
  void pushBack(const T_00d15d30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d15d30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rs_00d15d30; struct Tr_00d15d30; struct Ot_00d15d30; struct Ct_00d15d30 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual Ot_00d15d30* nc(const char* n, const void* k, Ot_00d15d30* p); virtual void b0(); virtual void b1(); virtual void b2(); virtual void b3(); virtual Rs_00d15d30* fr(const void* k, Rs_00d15d30* p); }; struct Ot_00d15d30 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual const char* nm(void* b); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void go(Tr_00d15d30* t); }; extern "C" { static void __attribute__((noinline)) stub_00d156d8(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b)); } } struct Ha_00d15d30 : hkArray_00d15d30<Ot_00d15d30*> { void r(int) __asm__("fn_00c86620"); void pb(Ot_00d15d30* x) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) r(4); m_data[m_size] = x; m_size++; } };
extern "C" void fn_01056a94(void*);
struct Mp_00d15d30 { u32 a[4]; void in() __asm__("fn_01056a94"); void ins(const char* k, void* v) __asm__("fn_01056a84"); }; static inline void i1(Mp_00d15d30* m) { if (m) m->in(); } static inline void i2(Mp_00d15d30* m) { m->in(); } static inline void i3(Mp_00d15d30& m) { m.in(); }
struct Rb_00d15d30 { virtual void v0(); }; struct Rg_00d15d30 : Rb_00d15d30, Mp_00d15d30 { virtual void v0(); Rg_00d15d30(Ct_00d15d30* c); };
Rg_00d15d30::Rg_00d15d30(Ct_00d15d30* c) { i1(this); hkArray_00d15d30<Ot_00d15d30*> a; for (Rs_00d15d30* r = c->fr(0, 0); r; r = c->fr(0, r)) stub_00d156d8(r, &a); for (Ot_00d15d30* k = c->nc(0, 0, 0); k; k = c->nc(0, 0, k)) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; } for (int i = 0; i < a.m_size; i++) { Ot_00d15d30* o = a[i]; char b[24]; ins(o->nm(b), o); } }
