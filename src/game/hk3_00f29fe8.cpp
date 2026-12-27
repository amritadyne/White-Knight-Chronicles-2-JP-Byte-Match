// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f29fe8 { char m_bool; hkBool_00f29fe8() {} hkBool_00f29fe8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f29fe8 { int m_finishing; };
struct hkThreadMemory_00f29fe8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f29fe8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f29fe8 { hkBaseObject_00f29fe8() {} virtual ~hkBaseObject_00f29fe8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f29fe8 : hkBaseObject_00f29fe8 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f29fe8() : m_referenceCount(1) {} hkReferencedObject_00f29fe8(const hkReferencedObject_00f29fe8&) { m_referenceCount = 1; }
    hkReferencedObject_00f29fe8(hkFinishLoadedObjectFlag_00f29fe8) {}
    virtual ~hkReferencedObject_00f29fe8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f29fe8* b = static_cast<hkReferencedObject_00f29fe8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f29fe8* b = static_cast<hkReferencedObject_00f29fe8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f29fe8> struct hkArray_00f29fe8 { T_00f29fe8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f29fe8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f29fe8(hkFinishLoadedObjectFlag_00f29fe8) {}
  ~hkArray_00f29fe8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f29fe8), 24); }
  T_00f29fe8& operator[](int i) { return m_data[i]; } const T_00f29fe8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f29fe8* begin() { return m_data; }
  void pushBack(const T_00f29fe8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct ND_00f29fe8 { ND_00f29fe8* nx; }; struct FL_00f29fe8 { ND_00f29fe8* h; int n; ND_00f29fe8* get() { ND_00f29fe8* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00f29fe8* p) { n++; p->nx = h; h = p; } }; struct MM_00f29fe8; extern "C" void fn_00c8e590(MM_00f29fe8*, int, void*, int); extern "C" void* fn_00c8e418(MM_00f29fe8*, int, int); struct MM_00f29fe8 { char z[36]; int lim; FL_00f29fe8 f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL_00f29fe8* q = &f[k]; q->put((ND_00f29fe8*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL_00f29fe8* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM_00f29fe8*)TM)
extern "C" void fn_00c8f930(MM_00f29fe8* m, void* p, int n, int k); struct Mt_00f29fe8 { u32 z[3]; float m_12, m_16; void sf(float a, float b) { m_16 = b; m_12 = a; } void sg(float a, float b) { m_12 = a; m_16 = b; } }; struct Lk_00f29fe8 { u32 z[16]; Mt_00f29fe8* m_64[4]; }; struct In_00f29fe8 { u32 z[6]; Lk_00f29fe8* m_24; }; struct Pr_00f29fe8 { In_00f29fe8* i; int k; }; struct Ch_00f29fe8 { int s, n, x; }; template<class T_00f29fe8> struct At_00f29fe8 { T_00f29fe8* d; int n; int c; void pv(T_00f29fe8 t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); d[n++] = t; } void ps(const T_00f29fe8& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); const int i = n; T_00f29fe8* e = &d[i]; n = i + 1; *e = t; } void pr(const T_00f29fe8& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); d[n++] = t; } void pb(const T_00f29fe8& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); d[n] = t; n++; } T_00f29fe8& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); return d[n++]; } T_00f29fe8& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f29fe8)); T_00f29fe8& r = d[n]; n++; return r; } };  template<class T_00f29fe8> struct Al_00f29fe8 : At_00f29fe8<T_00f29fe8> { Al_00f29fe8() { this->d = 0; this->n = 0; this->c = 0x80000000; } ~Al_00f29fe8() { if (this->c >= 0) fn_00c8f930(MT, this->d, (this->c & 0x3fffffff) * sizeof(T_00f29fe8), 24); } }; struct PM_00f29fe8 { u32 z[2]; Ch_00f29fe8* m_8; u32 y[2]; Pr_00f29fe8* m_20; void sm(int c, int w, float a, float b); };
void PM_00f29fe8::sm(int c, int w, float a, float b) { Al_00f29fe8<Mt_00f29fe8*> l; const Ch_00f29fe8& h = m_8[c]; for (int i = 0; i < h.n; i++) { const Pr_00f29fe8& p = m_20[h.s + i]; Mt_00f29fe8* m = p.i->m_24[p.k].m_64[w]; if (m) l.pr(m); } if (l.n) { a /= l.n; b /= l.n; for (int i = 0; i < l.n; i++) { Mt_00f29fe8* m = l.d[i]; m->m_12 = a; m->m_16 = b; } } }
// as ._ZN11PM_00f29fe82smEiiff 00f29fe8
