// flags: -O2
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
extern "C" void fn_00c86620(void* a, int n) throw();
template <class T_00d15d30> struct hkArray_00d15d30 { T_00d15d30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d15d30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d15d30(hkFinishLoadedObjectFlag_00d15d30) {}
  ~hkArray_00d15d30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d15d30), 24); }
  T_00d15d30& operator[](int i) { return m_data[i]; } const T_00d15d30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d15d30* begin() { return m_data; }
  void pushBack(const T_00d15d30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d15d30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rs_00d15d30; struct Tr_00d15d30; struct Ot_00d15d30; struct Ct_00d15d30 { virtual void a0() throw(); virtual void a1() throw(); virtual void a2() throw(); virtual void a3() throw(); virtual void a4() throw(); virtual void a5() throw(); virtual void a6() throw(); virtual void a7() throw(); virtual void a8() throw(); virtual Ot_00d15d30* nc(const char* n, const void* k, Ot_00d15d30* p) throw(); virtual void b0() throw(); virtual void b1() throw(); virtual void b2() throw(); virtual void b3() throw(); virtual Rs_00d15d30* fr(const void* k, Rs_00d15d30* p) throw(); }; struct Ot_00d15d30 { virtual void a0() throw(); virtual void a1() throw(); virtual void a2() throw(); virtual void a3() throw(); virtual void a4() throw(); virtual const char* nm(void* b) throw(); virtual void a6() throw(); virtual void a7() throw(); virtual void a8() throw(); virtual void a9() throw(); virtual void a10() throw(); virtual void a11() throw(); virtual void a12() throw(); virtual void a13() throw(); virtual void go(Tr_00d15d30* t) throw(); }; extern "C" { static void __attribute__((noinline)) stub_00d156d8(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b)); } } struct Ha_00d15d30 : hkArray_00d15d30<Ot_00d15d30*> { void r(int) __asm__("fn_00c86620"); void pb(Ot_00d15d30* x) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) r(4); m_data[m_size] = x; m_size++; } };
struct Mp_00d15d30 { u32 a[4]; Mp_00d15d30() __asm__("fn_01056a94"); void ins(const char* k, void* v) throw() __asm__("fn_01056a84"); }; struct Rg_00d15d30 { virtual void v0(); Mp_00d15d30 m; Rg_00d15d30(Ct_00d15d30* c); };
static inline void go_00d15d30(Rg_00d15d30* z, Ct_00d15d30* c) { u32 h9_ = (u32)c;  hkArray_00d15d30<Ot_00d15d30*> a; for (Rs_00d15d30* r = ((Ct_00d15d30*)h9_)->fr(0, 0); r; r = c->fr(0, r)) stub_00d156d8(r, &a); for (Ot_00d15d30* k = c->nc(0, 0, 0); k; k = c->nc(0, 0, k)) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; } for (int i = 0; i < a.m_size; i++) { Ot_00d15d30* o = a[i]; char b[24]; z->m.ins(o->nm(b), o); }  }
Rg_00d15d30::Rg_00d15d30(Ct_00d15d30* c) { go_00d15d30(this, c); }
