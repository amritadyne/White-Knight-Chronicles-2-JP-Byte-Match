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
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Mo { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void lv(const hkV& v); virtual void av(const hkV& v); u32 z[3]; hkV m_16; }; extern const hkV g_01557280; struct En { u32 z[56]; Mo m_224; Mo* mo() { return &m_224; } }; struct Is; struct Wl; extern "C" { bool fn_00e68d28(void* s, En** e, int n, int k); void fn_00c86620(void*, int); void fn_01056db4(float, hkV*); void fn_00e394b0(Wl*, Is*); } struct Is { u32 z[8]; u16 m_32; u16 a; u32 f0 : 16; u32 f1 : 2; u32 f2 : 2; u32 f3 : 12; u32 y[7]; float m_68; En** m_72; int m_76; }; struct Ia { Is** d; int n; int c; Is*& operator[](int i) { return d[i]; } void pb(Is* i) { if (n == (c & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = i; } void ra(int i) { n--; } }; struct Wl { u32 z[10]; Ia m_40, m_52; u32 y[96]; float m_448; };
void f(Wl* w, Is* s) { if (!fn_00e68d28(&w->m_448, s->m_72, s->m_76, 224)) { s->f2 = 1; return; } Ia& a = w->m_52; a.pb(s); Ia& b = w->m_40; b[s->m_32] = b[b.n - 1]; b[s->m_32]->m_32 = s->m_32; b.n--; s->m_32 = a.n - 1; s->f1 = 0; s->m_68 = w->m_448; for (int i = 0; i < s->m_76; i++) { En* e = s->m_72[i]; fn_01056db4(s->m_68, &e->m_224.m_16); Mo* m = e->mo(); m->lv(g_01557280); m->av(g_01557280); } fn_00e394b0(w, s); }
// as ._Z1fP2WlP2Is 00e3fe98
