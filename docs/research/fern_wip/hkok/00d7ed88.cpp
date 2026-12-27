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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const VB g_01215f60, g_01215f70; struct Tf { hkV c0, c1, c2, c3; const hkV& col(int i) const { return (&c0)[i]; } }; static inline V4 ri(const Tf& t, V4 v) { V4 a = t.c0.q, b = t.col(1).q, c = t.col(2).q; V4 h = vec_mergeh(a, c); V4 l = vec_mergel(a, c); V4 r0 = vec_mergeh(h, b); V4 r1 = vec_perm(h, b, g_01215f70); V4 r2 = vec_perm(l, b, g_01215f60); V4 x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); } static inline void rio(hkV& o, const Tf& t, const hkV& p) { o.q = ri(t, vec_sub(p.q, t.c3.q)); } struct Hd { u32 z; s8 a, m_5; }; struct Ri { hkV m_0, m_16; u32 a, m_36; u32 b, c; }; struct Rs { u32 a; float m_4; }; struct Cl; struct Si { hkV m_0, m_16; u32 m_32; }; struct Sh { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void cr(const Si& i, const Cl& c, Rs& r) const; }; struct Cl { const Sh* m_0; u32 z; const Tf* m_8; }; struct Fi { virtual void a0(); virtual void a1(); virtual hkBool en(const Ri& i, const Cl& c) const; }; struct Rc { u32 v; const Ri* m_4; const Fi* m_8; char* m_12; int m_16; u32 y[3]; Si m_32; float ad(const Hd* h, int i); };
float Rc::ad(const Hd* h, int i) { const Cl* c = (const Cl*)((const char*)h + h->m_5); Rs* r = (Rs*)(m_12 + i * m_16); const Sh* s = c->m_0; if (s) { const Ri& in = m_4[i]; if (m_8->en(in, *c)) { const Tf& t = *c->m_8; m_32.m_0.q = ri(t, vec_sub((*(const hkV*)m_4).q, t.c3.q)); m_32.m_16.q = ri(t, vec_sub(in.m_16.q, t.c3.q)); m_32.m_32 = in.m_36; s->cr(m_32, *c, *r); } } return r->m_4; }
// as ._ZN2Rc2adEPK2Hdi 00d7ed88
