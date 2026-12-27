// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3aec0 { char m_bool; hkBool_00f3aec0() {} hkBool_00f3aec0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3aec0 { int m_finishing; };
struct hkThreadMemory_00f3aec0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3aec0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3aec0 {  virtual ~hkBaseObject_00f3aec0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f3aec0 : hkBaseObject_00f3aec0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f3aec0() { m_referenceCount = 1; } 
    hkReferencedObject_00f3aec0(hkFinishLoadedObjectFlag_00f3aec0) {}
    virtual ~hkReferencedObject_00f3aec0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3aec0* b = static_cast<hkReferencedObject_00f3aec0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3aec0* b = static_cast<hkReferencedObject_00f3aec0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3aec0> struct hkArray_00f3aec0 { T_00f3aec0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3aec0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3aec0(hkFinishLoadedObjectFlag_00f3aec0) {}
  ~hkArray_00f3aec0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3aec0), 24); }
  T_00f3aec0& operator[](int i) { return m_data[i]; } const T_00f3aec0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3aec0* begin() { return m_data; }
  void pushBack(const T_00f3aec0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3aec0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c8f930(struct MM_00f3aec0*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM_00f3aec0*, void*); } struct ND_00f3aec0 { ND_00f3aec0* nx; }; struct FL_00f3aec0 { ND_00f3aec0* h; int n; void put(ND_00f3aec0* p) { n++; p->nx = h; h = p; } }; struct MM_00f3aec0 { void rl(ND_00f3aec0* p, int k, int s) { if (f[k].n < lim) { FL_00f3aec0* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } char z[36]; int lim; FL_00f3aec0 f[17]; void rel(ND_00f3aec0* p, int k, int s) { if (f[k].n < lim) { FL_00f3aec0* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM_00f3aec0* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T_00f3aec0> struct Hk_00f3aec0 { T_00f3aec0* d; int n; int cap; Hk_00f3aec0() { d = 0; n = 0; cap = 0x80000000; } T_00f3aec0& operator[](int i) { return d[i]; } ~Hk_00f3aec0() { if (cap >= 0) fn_00c8f930(((MM_00f3aec0*)TM), d, (cap & 0x3fffffff) * sizeof(T_00f3aec0), 24); } }; struct Wd_00f3aec0; struct Hb_00f3aec0 { char b; }; struct En_00f3aec0 : hkReferencedObject_00f3aec0 { Wd_00f3aec0* m_8; }; extern "C" void fn_00e0a6d0(Hb_00f3aec0*, Wd_00f3aec0*, En_00f3aec0*); struct Qe_00f3aec0 { En_00f3aec0** d; int m_4, m_8, m_12, m_16; En_00f3aec0* dr() { En_00f3aec0* e = d[m_8++]; if (m_8 == m_4) m_8 = 0; m_16--; return e; } hkBool_00f3aec0 ie() const { return m_16 == 0; } hkBool_00f3aec0 ne() const { return m_16 != 0; } bool ib() const { return m_16 == 0; } int sz() const { return m_16; } void dq(En_00f3aec0*& e) { e = d[m_8++]; if (m_4 == m_8) m_8 = 0; m_16--; } ~Qe_00f3aec0() { if (m_4) fn_00c8f930(((MM_00f3aec0*)TM), d, m_4 * 4, 24); } static void operator delete(void* p) { ((MM_00f3aec0*)TM)->rl((ND_00f3aec0*)p, 2, 22); } }; struct Ls_00f3aec0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void er(En_00f3aec0* e); }; struct La_00f3aec0 { Ls_00f3aec0** d; int n; int c; Ls_00f3aec0*& operator[](int i) { return d[i]; } }; struct FA_00f3aec0 : hkReferencedObject_00f3aec0 { u32 z[3]; La_00f3aec0 m_20; u32 y[12]; virtual ~FA_00f3aec0() __asm__("fn_00f3c020"); virtual void f0(); void fr(En_00f3aec0* e) { La_00f3aec0& l = m_20; for (int i = l.n - 1; i >= 0; i--) l[i]->er(e); } void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject_00f3aec0*)p)->m_memSizeAndFlags, 20); } }; struct BG_00f3aec0 : FA_00f3aec0 { Qe_00f3aec0* m_80; virtual ~BG_00f3aec0(); virtual void f0(); };
BG_00f3aec0::~BG_00f3aec0() { while (!m_80->ie()) { En_00f3aec0* e; m_80->dq(e); fr(e); if (e->m_8) { Hb_00f3aec0 t; fn_00e0a6d0(&t, e->m_8, e); } e->removeReference(); } delete m_80; }
// as ._ZN11BG_00f3aec0D0Ev 00f3aec0
