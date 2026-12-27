// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d16680 { char m_bool; hkBool_00d16680() {} hkBool_00d16680(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d16680 { int m_finishing; };
struct hkThreadMemory_00d16680 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d16680* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d16680 { hkBaseObject_00d16680() { }  hkBaseObject_00d16680(int) {} virtual ~hkBaseObject_00d16680() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d16680 : hkBaseObject_00d16680 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d16680() : m_referenceCount(1) {} 
    hkReferencedObject_00d16680(hkFinishLoadedObjectFlag_00d16680) {}
    virtual ~hkReferencedObject_00d16680() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d16680* b = static_cast<hkReferencedObject_00d16680*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d16680* b = static_cast<hkReferencedObject_00d16680*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d16680> struct hkArray_00d16680 { T_00d16680* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d16680() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d16680(hkFinishLoadedObjectFlag_00d16680) {}
  ~hkArray_00d16680() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d16680), 24); }
  T_00d16680& operator[](int i) { return m_data[i]; } const T_00d16680& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d16680* begin() { return m_data; }
  void pushBack(const T_00d16680& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d16680)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c8f930(struct MM_00d16680*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM_00d16680*, void*); } struct ND_00d16680 { ND_00d16680* nx; }; struct FL_00d16680 { ND_00d16680* h; int n; void put(ND_00d16680* p) { n++; p->nx = h; h = p; } }; struct MM_00d16680 { char z[36]; int lim; FL_00d16680 f[17]; void rel(ND_00d16680* p, int k, int s) { if (f[k].n < lim) { FL_00d16680* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM_00d16680* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T_00d16680> struct Hk_00d16680 { T_00d16680* d; int n; int cap; Hk_00d16680() { d = 0; n = 0; cap = 0x80000000; } T_00d16680& operator[](int i) { return d[i]; } ~Hk_00d16680() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T_00d16680), 24); } }; struct It_00d16680; struct Sm_00d16680; extern "C" { It_00d16680* fn_01056aa4(const Sm_00d16680*); hkBool_00d16680 fn_01056ad4(const Sm_00d16680*, It_00d16680*); void* fn_01056b34(const Sm_00d16680*, It_00d16680*); It_00d16680* fn_01056ac4(const Sm_00d16680*, It_00d16680*); void fn_01056b04(Sm_00d16680*); void fn_01056ae4(Sm_00d16680*); } struct Sm_00d16680 { u32 z[4]; ~Sm_00d16680() {  fn_01056ae4(this); } static void operator delete(void* p) { tls_m->rel((ND_00d16680*)p, 1, 29); } }; struct P8_00d16680 { u32 a[2]; }; struct P16_00d16680 { u32 a[4]; }; struct T0_00d16680 { Hk_00d16680<P8_00d16680> a; Hk_00d16680<P16_00d16680> b; Hk_00d16680<P8_00d16680> c; Hk_00d16680<P8_00d16680> d; Sm_00d16680* m_48; ~T0_00d16680(); };
T0_00d16680::~T0_00d16680() { Sm_00d16680* m = m_48; if (m) { It_00d16680* i = fn_01056aa4(m); while (fn_01056ad4(m, i)) { void* v = fn_01056b34(m, i); fn_00c90708(tls_m, v); i = fn_01056ac4(m, i); } fn_01056b04(m); delete m; } }
// as ._ZN11T0_00d16680D1Ev 00d16680
