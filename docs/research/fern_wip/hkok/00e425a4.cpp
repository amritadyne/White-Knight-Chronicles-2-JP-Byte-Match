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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Bb { unsigned long long x[4] __attribute__((aligned(16))); }; struct Tm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)m_28 < (u32)e) return (char*)al(n); m_16 = e; return r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Ph { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void ga(Bb& b) const; u32 z[8]; u32 m_36; u32 zz[4]; struct Cl { void* m_0; u32 y[4]; u32 m_20; } m_16; u32 y[2]; Bb m_48; }; struct Wd { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void rm(Ph** p, int n, struct Si* s, int k); }; struct Pr { u32 a, b; }; struct Ar { Pr* d; int n; int c; void rel() { if (c >= 0) tls_m->dc(d, c * 8, 24); } Ar() { d = 0; n = 0; c = 0x80000000; } ~Ar() { if (c >= 0) tls_m->dc(d, c * 8, 24); } }; struct La : Ar { Pr* s; La(int k) { Pr* q = (Pr*)tls_m->gt((k * 8 + 16) & ~15); d = q; s = q; c = k | 0x80000000; } ~La() { tls_m->rl(s); } }; struct Bp { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o6_(); virtual void ro(u32* h, const Bb& b, La& o); }; extern "C" void fn_01056c54(void* f, Pr* p, int n, void* k); extern "C" void fn_00dfab38(void* m, Ph** p, int n); struct Si { u32 z[2]; Wd* m_8; u32 y[18]; Bp* m_84; u32 x[2]; void* m_96; u32 w0[4]; struct Mz { void ad(Ph** p, int n) __asm__("fn_00dfab38"); }* m_116; struct Fi { u32 z[2]; u32 m_8; }* m_120; u32 w[183]; int m_856; void rp(Ph* p); };extern "C" void fn_00e01db4(Ph*, const Bb&);
void Si::rp(Ph* p) { La a(m_856); Bb b; p->ga(b); m_84->ro(&p->m_36, b, a); fn_00e01db4(p, b); if (a.n) fn_01056c54(m_96, a.d, a.n, m_120 ? &m_120->m_8 : 0); }
// as ._ZN2Si2rpEP2Ph 00e425a4
