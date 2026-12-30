#include "wkc2.h"
#include <altivec.h>
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* volatile m_data; volatile int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CC { virtual ~CC() {} virtual void c0(); }; struct SC { virtual ~SC() {} virtual void c0(); virtual void c1(); virtual void c2(); }; struct RS { virtual ~RS() {} virtual void c0(); }; struct RC { virtual ~RC() {} virtual void c0(); }; struct CF : hkReferencedObject, CC, SC, RS, RC { u32 z[2]; int t; u32 y[3]; virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); }; struct EL { virtual ~EL() {} virtual void e0(); }; extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c90708(struct MM*, void*); } struct ND { ND* nx; }; struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM { void* al(int k, int s) { FL* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((ND*)p)->nx; } else p = sl(k, s); return p; } void* sl(int, int) __asm__("fn_00c8e418"); char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { (&f[k])->put(p); } else fn_00c8e590(this, k, p, s); } };  template <class T> struct Hk { T* d; int n; int cap; Hk() { n = d = 0; cap = 0x80000000; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(TM, d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct A0 { void** d; u16 n; u16 c; A0() : d(0), n(0), c(0x8000) {} int ix(const void* p) const { for (int i = 0; i < n; i++) if (d[i] == p) return i; return -1; } }; struct Ls8 { A0 a, b; Ls8() {} static void* operator new(unsigned int) { return ((MM*)TM)->al(1, 4); } }; struct EN { u32 z[55]; Ls8* m_220; void rm(EL* p) __asm__("fn_00df3ff4"); Ls8* gt() { if (!m_220) { m_220 = (new Ls8); } return m_220; } A0& lb() { return gt()->b; } }; struct X : CF, EL { void operator delete(void* p) { TM->deallocateChunk(p, ((u16*)p)[2], 40); } hkArray<EN*> m_52; virtual ~X(); virtual void cf0(); };
static inline EN*& ge(hkArray<EN*>& a, int i) { return a.m_data[i]; }
static inline EN* gf(const hkArray<EN*>& a, int i) { EN* const* const p = a.m_data; return p[i]; }
X::~X() { hkArray<EN*>& A = m_52; for (int i = 0; i < A.m_size; i++) { __asm__(""); EN* const e = (*(EN**)((u32)i * 4 + (u32)A.m_data)); if (e->lb().ix(static_cast<EL*>(this)) >= 0) (*(EN**)((u32)i * 4 + (u32)A.m_data))->rm(this); } }

// as ._ZN1XD2Ev 00f2b518
// as ._ZN1XD1Ev 00f2b768
// as ._ZN1XD0Ev 00f2b9e0
