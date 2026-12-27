// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e4f68c { char m_bool; hkBool_00e4f68c() {} hkBool_00e4f68c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e4f68c { int m_finishing; };
struct hkThreadMemory_00e4f68c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e4f68c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e4f68c {  virtual ~hkBaseObject_00e4f68c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e4f68c : hkBaseObject_00e4f68c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e4f68c() { m_referenceCount = 1; } 
    hkReferencedObject_00e4f68c(hkFinishLoadedObjectFlag_00e4f68c) {}
    virtual ~hkReferencedObject_00e4f68c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e4f68c* b = static_cast<hkReferencedObject_00e4f68c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e4f68c* b = static_cast<hkReferencedObject_00e4f68c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e4f68c> struct hkArray_00e4f68c { T_00e4f68c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e4f68c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e4f68c(hkFinishLoadedObjectFlag_00e4f68c) {}
  ~hkArray_00e4f68c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e4f68c), 24); }
  T_00e4f68c& operator[](int i) { return m_data[i]; } const T_00e4f68c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e4f68c* begin() { return m_data; }
  void pushBack(const T_00e4f68c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e4f68c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct ND_00e4f68c { ND_00e4f68c* nx; }; struct FL_00e4f68c { ND_00e4f68c* h; int n; ND_00e4f68c* get() { ND_00e4f68c* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00e4f68c* p) { n++; p->nx = h; h = p; } }; struct MM_00e4f68c; extern "C" void fn_00c8e590(MM_00e4f68c*, int, void*, int); extern "C" void* fn_00c8e418(MM_00e4f68c*, int, int); struct MM_00e4f68c { char z[36]; int lim; FL_00e4f68c f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL_00e4f68c* q = &f[k]; q->put((ND_00e4f68c*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL_00e4f68c* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM_00e4f68c*)TM)
struct L1_00e4f68c { virtual ~L1_00e4f68c() {} virtual void a1(); virtual void a4(); virtual void a5(); virtual void a2(); virtual void a3(); }; struct L2_00e4f68c { virtual ~L2_00e4f68c() {} virtual void b1(); }; struct Wd_00e4f68c { void r1(L1_00e4f68c* l) __asm__("fn_00e05808"); void r2(L2_00e4f68c* l) __asm__("fn_00e05880"); }; struct Kt_00e4f68c { ~Kt_00e4f68c() __asm__("fn_01056e34"); static void operator delete(void* p) { MT->rel(p, 5, 20); } }; struct KM_00e4f68c : hkReferencedObject_00e4f68c, L1_00e4f68c, L2_00e4f68c { Wd_00e4f68c* m_16; Kt_00e4f68c* m_20; virtual ~KM_00e4f68c(); virtual void kk0(); virtual void kk1(); virtual void kk2(); virtual void kk3(); virtual void kk4(); virtual void kk5(); void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject_00e4f68c*)p)->m_memSizeAndFlags, 40); } };
KM_00e4f68c::~KM_00e4f68c() { m_16->r1(this); m_16->r2(this); delete m_20; }
// as ._ZN11KM_00e4f68cD1Ev 00e4f68c
