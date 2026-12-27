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
extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { void rl(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; Hk() { d = 0; n = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(((MM*)TM), d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Wd; struct Hb { char b; }; struct En : hkReferencedObject { Wd* m_8; }; extern "C" void fn_00e0a6d0(Hb*, Wd*, En*); struct Qe { En** d; int m_4, m_8, m_12, m_16; En* dr() { En* e = d[m_8++]; if (m_8 == m_4) m_8 = 0; m_16--; return e; } hkBool ie() const { return m_16 == 0; } hkBool ne() const { return m_16 != 0; } bool ib() const { return m_16 == 0; } int sz() const { return m_16; } void dq(En*& e) { e = d[m_8++]; if (m_4 == m_8) m_8 = 0; m_16--; } ~Qe() { if (m_4) fn_00c8f930(((MM*)TM), d, m_4 * 4, 24); } static void operator delete(void* p) { ((MM*)TM)->rl((ND*)p, 2, 22); } }; struct Ls { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void er(En* e); }; struct La { Ls** d; int n; int c; Ls*& operator[](int i) { return d[i]; } }; struct FA : hkReferencedObject { u32 z[3]; La m_20; u32 y[12]; virtual ~FA() __asm__("fn_00f3c020"); virtual void f0(); void fr(En* e) { La& l = m_20; for (int i = l.n - 1; i >= 0; i--) l[i]->er(e); } void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject*)p)->m_memSizeAndFlags, 20); } }; struct BG : FA { Qe* m_80; virtual ~BG(); virtual void f0(); };
BG::~BG() { while (!m_80->ie()) { En* e; m_80->dq(e); fr(e); if (e->m_8) { Hb t; fn_00e0a6d0(&t, e->m_8, e); } e->removeReference(); } delete m_80; }
// as ._ZN2BGD0Ev 00f3aec0
