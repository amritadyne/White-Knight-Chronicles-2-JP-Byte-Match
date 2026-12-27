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
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } }; extern __thread MM* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; Hk() { d = 0; n = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_m, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct It; struct Sm; extern "C" { It* fn_01056aa4(const Sm*); hkBool fn_01056ad4(const Sm*, It*); void* fn_01056b34(const Sm*, It*); It* fn_01056ac4(const Sm*, It*); void fn_01056b04(Sm*); void fn_01056ae4(Sm*); } struct Sm { u32 z[4]; ~Sm() {  fn_01056ae4(this); } static void operator delete(void* p) { tls_m->rel((ND*)p, 1, 29); } }; struct P8 { u32 a[2]; }; struct P16 { u32 a[4]; }; struct T0 { Hk<P8> a; Hk<P16> b; Hk<P8> c; Hk<P8> d; Sm* m_48; ~T0(); };
T0::~T0() { Sm* m = m_48; if (m) { It* i = fn_01056aa4(m); while (fn_01056ad4(m, i)) { void* v = fn_01056b34(m, i); fn_00c90708(tls_m, v); i = fn_01056ac4(m, i); } fn_01056b04(m); delete m; } }
// as ._ZN2T0D2Ev 00d162b0
