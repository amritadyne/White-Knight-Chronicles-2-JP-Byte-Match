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
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Rb { u32 z[6]; u32 m_24; }; struct At { enum T { X = -1, Y = 23 }; u16 m_0_; T ty() const { return (T)m_0_; } u32 z[4]; const At* m_20; }; struct Q; struct CD { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void v(const Q& q); }; struct Ci { u32 z[3]; CD* m_12; u32 y; Rb* m_20; Rb* m_24; }; struct En { u32 z[40]; u32 m_160; }; struct Ct { Ci* m_0; En* m_4; En* m_8; const At* m_12; u16 m_16; u8 m_18; u8 m_19; u32 y[2]; u32 m_28; }; struct Q { u8 z[160]; u32 m_160; u32 a1[3]; u32 m_176; u32 a2[3]; u32 m_192; u32 a3[3]; u32 m_208; u32 a4[11]; Ci* m_256; u32 a5[3]; u32 m_272; u32 a6[19]; } __attribute__((aligned(16))); struct A { u32 z[4]; Q m_16; }; struct S { u32 z[12]; u32 m_48; u32 y[17]; Ct** m_120; int m_124; }; struct C { u32 z[4]; S* m_16; }; struct B; extern "C" { void fn_00e64f10(CD*, const Q&, const At*); int fn_00cb2340(const B&, const C&, const C&, int); } 
int f(const A* a, const B& b, const C& c) { S* s = c.m_16; Q q = a->m_16; if (s->m_124 > 0) { tl("LtIntegrate", "StConstraintCallbacks"); for (int i = 0; i < s->m_124; i++) { Ct* k = s->m_120[i]; q.m_256 = k->m_0; q.m_272 = k->m_28; q.m_160 = s->m_48 + k->m_4->m_160; q.m_176 = s->m_48 + k->m_8->m_160; q.m_192 = k->m_0->m_20->m_24; q.m_208 = k->m_0->m_24->m_24; if (k->m_18 & 1) { CD* cd = k->m_0->m_12; const At* x = k->m_12; while (x->ty() > 22) x = x->m_20; fn_00e64f10(k->m_0->m_12, q, x); } if (k->m_18 & 4) { CD* d = k->m_0->m_12; d->v(q); } } TM->deallocateChunk(s->m_120, s->m_124 * 4, 3); s->m_120 = 0; s->m_124 = 0; tm("lt"); } return fn_00cb2340(b, c, c, 0); }
// as ._Z1fPK1ARK1BRK1C 00e33af0
