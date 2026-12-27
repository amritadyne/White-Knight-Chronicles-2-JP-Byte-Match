// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e519d8 { char m_bool; hkBool_00e519d8() {} hkBool_00e519d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e519d8 { int m_finishing; };
struct hkThreadMemory_00e519d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e519d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e519d8 {  virtual ~hkBaseObject_00e519d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e519d8 : hkBaseObject_00e519d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e519d8() { m_referenceCount = 1; } 
    hkReferencedObject_00e519d8(hkFinishLoadedObjectFlag_00e519d8) {}
    virtual ~hkReferencedObject_00e519d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e519d8* b = static_cast<hkReferencedObject_00e519d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e519d8* b = static_cast<hkReferencedObject_00e519d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e519d8> struct hkArray_00e519d8 { T_00e519d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e519d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e519d8(hkFinishLoadedObjectFlag_00e519d8) {}
  ~hkArray_00e519d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e519d8), 24); }
  T_00e519d8& operator[](int i) { return m_data[i]; } const T_00e519d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e519d8* begin() { return m_data; }
  void pushBack(const T_00e519d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e519d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e519d8 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e519d8* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e519d8 { const char* n; u32 t; u32 w; }; struct E4_00e519d8 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e519d8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e519d8*)p)->n = n; ((E3_00e519d8*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e519d8* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e519d8* e = (E4_00e519d8*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Cg_00e519d8; struct At_00e519d8 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void* oi(); virtual void* gi(); }; struct SC_00e519d8 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual Cg_00e519d8* gc(); void c(At_00e519d8* a); }; struct Cg_00e519d8 { void fn(const At_00e519d8* i, int n) __asm__("fn_00e3b6d8"); void f2(const At_00e519d8* i, int n) { fn(i, n); } void f3(const At_00e519d8& i, int n) { f2(&i, n); } };
void SC_00e519d8::c(At_00e519d8* a0) { Cg_00e519d8* c = gc(); At_00e519d8& a = *a0; if (c) { a.gi(); tm("TtClrSurfVel"); c->fn(&a, 26); tm("Et"); } }
// as ._ZN11SC_00e519d81cEP11At_00e519d8 00e519d8
