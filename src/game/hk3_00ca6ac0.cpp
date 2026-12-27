// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca6ac0 { char m_bool; hkBool_00ca6ac0() {} hkBool_00ca6ac0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca6ac0 { int m_finishing; };
struct hkThreadMemory_00ca6ac0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca6ac0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca6ac0 {  virtual ~hkBaseObject_00ca6ac0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca6ac0 : hkBaseObject_00ca6ac0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca6ac0() { m_referenceCount = 1; } 
    hkReferencedObject_00ca6ac0(hkFinishLoadedObjectFlag_00ca6ac0) {}
    virtual ~hkReferencedObject_00ca6ac0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca6ac0* b = static_cast<hkReferencedObject_00ca6ac0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca6ac0* b = static_cast<hkReferencedObject_00ca6ac0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca6ac0> struct hkArray_00ca6ac0 { T_00ca6ac0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca6ac0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca6ac0(hkFinishLoadedObjectFlag_00ca6ac0) {}
  ~hkArray_00ca6ac0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca6ac0), 24); }
  T_00ca6ac0& operator[](int i) { return m_data[i]; } const T_00ca6ac0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca6ac0* begin() { return m_data; }
  void pushBack(const T_00ca6ac0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca6ac0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};

struct ND_00ca6ac0 { ND_00ca6ac0* nx; };
struct FL_00ca6ac0 { ND_00ca6ac0* h; int n; ND_00ca6ac0* get() { ND_00ca6ac0* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00ca6ac0* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM_00ca6ac0*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM_00ca6ac0 { char z[36]; int lim; FL_00ca6ac0 f[17]; void rel(ND_00ca6ac0* p, int k, int s) { if (f[k].n < lim) { FL_00ca6ac0* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT_00ca6ac0 { MM_00ca6ac0* f_0; };
extern __thread MT_00ca6ac0 tls_00bdd1b0_0;
struct B0_00ca6ac0 { virtual ~B0_00ca6ac0() {} };
struct RO_00ca6ac0 : B0_00ca6ac0 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00ca6ac0*)p)->size, 27); } };
struct X_00ca6ac0 : RO_00ca6ac0 { virtual ~X_00ca6ac0() {} };
template <class T_00ca6ac0> struct Hk_00ca6ac0 { T_00ca6ac0* d; int n; int cap; T_00ca6ac0& operator[](int i) { return d[i]; } void cd() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca6ac0), 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk_00ca6ac0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca6ac0), 24); } };
struct Q_00ca6ac0 { Hk_00ca6ac0<char> a; void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND_00ca6ac0*)p, 1, 24); } };
struct T_00ca6ac0 : X_00ca6ac0 { Q_00ca6ac0* q; int y; int x; virtual ~T_00ca6ac0(); };
T_00ca6ac0::~T_00ca6ac0() { if (!x) delete q; }
// as ._ZN10T_00ca6ac0D1Ev 00ca6ac0
