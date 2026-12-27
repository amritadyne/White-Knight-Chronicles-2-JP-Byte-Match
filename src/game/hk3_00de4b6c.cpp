// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de4b6c { char m_bool; hkBool_00de4b6c() {} hkBool_00de4b6c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de4b6c { int m_finishing; };
struct hkThreadMemory_00de4b6c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de4b6c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de4b6c {  virtual ~hkBaseObject_00de4b6c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de4b6c : hkBaseObject_00de4b6c {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00de4b6c() { m_referenceCount = 1; } hkReferencedObject_00de4b6c(const hkReferencedObject_00de4b6c&) { m_referenceCount = 1; }
    hkReferencedObject_00de4b6c(hkFinishLoadedObjectFlag_00de4b6c) {}
    virtual ~hkReferencedObject_00de4b6c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de4b6c* b = static_cast<hkReferencedObject_00de4b6c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de4b6c* b = static_cast<hkReferencedObject_00de4b6c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de4b6c> struct hkArray_00de4b6c { T_00de4b6c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de4b6c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de4b6c(hkFinishLoadedObjectFlag_00de4b6c) {}
  ~hkArray_00de4b6c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de4b6c), 24); }
  T_00de4b6c& operator[](int i) { return m_data[i]; } const T_00de4b6c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de4b6c* begin() { return m_data; }
  void pushBack(const T_00de4b6c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de4b6c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00de4b6c { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00de4b6c* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00de4b6c { const char* n; u32 t; u32 w; }; struct E4_00de4b6c { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00de4b6c* s = tms; E3_00de4b6c* e = (E3_00de4b6c*)s->m_16; if ((E3_00de4b6c*)s->m_48 > e) { e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00de4b6c* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00de4b6c* e = (E4_00de4b6c*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Sh_00de4b6c { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual hkBool_00de4b6c is(const void* t, struct Cb_00de4b6c& c) const; }; struct Cb_00de4b6c { u32 z[8]; int m_32[8]; int m_64; }; struct Ow_00de4b6c { u32 z[6]; const Sh_00de4b6c* m_24; }; 
hkBool_00de4b6c f_00de4b6c(const Ow_00de4b6c* s, const void* t, Cb_00de4b6c* c) { tm("TtrcBvShape"); c->m_64++; hkBool_00de4b6c r = s->m_24->is(t, *c); c->m_64--; if (r) c->m_32[c->m_64] = 0; tm("Et"); return r; }
// as ._Z10f_00de4b6cPK11Ow_00de4b6cPKvP11Cb_00de4b6c 00de4b6c
