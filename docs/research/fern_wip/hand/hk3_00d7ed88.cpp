// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7ed88 { char m_bool; hkBool_00d7ed88() {} hkBool_00d7ed88(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7ed88 { int m_finishing; };
struct hkThreadMemory_00d7ed88 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7ed88* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7ed88 {  virtual ~hkBaseObject_00d7ed88() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7ed88 : hkBaseObject_00d7ed88 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d7ed88() { m_referenceCount = 1; } 
    hkReferencedObject_00d7ed88(hkFinishLoadedObjectFlag_00d7ed88) {}
    virtual ~hkReferencedObject_00d7ed88() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7ed88* b = static_cast<hkReferencedObject_00d7ed88*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7ed88* b = static_cast<hkReferencedObject_00d7ed88*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7ed88> struct hkArray_00d7ed88 { T_00d7ed88* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7ed88() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7ed88(hkFinishLoadedObjectFlag_00d7ed88) {}
  ~hkArray_00d7ed88() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7ed88), 24); }
  T_00d7ed88& operator[](int i) { return m_data[i]; } const T_00d7ed88& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7ed88* begin() { return m_data; }
  void pushBack(const T_00d7ed88& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7ed88)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d7ed88 { V4 q; void sn(const hkV_00d7ed88& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const VB g_01215f60, g_01215f70; struct Tf_00d7ed88 { hkV_00d7ed88 c0, c1, c2, c3; const hkV_00d7ed88& col(int i) const { return (&c0)[i]; } }; static inline V4 ri(const Tf_00d7ed88& t, V4 v) { V4 a = t.c0.q, b = t.col(1).q, c = t.col(2).q; V4 h = vec_mergeh(a, c); V4 l = vec_mergel(a, c); V4 r0 = vec_mergeh(h, b); V4 r1 = vec_perm(h, b, g_01215f70); V4 r2 = vec_perm(l, b, g_01215f60); V4 x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); } static inline void rio(hkV_00d7ed88& o, const Tf_00d7ed88& t, const hkV_00d7ed88& p) { o.q = ri(t, vec_sub(p.q, t.c3.q)); } struct Hd_00d7ed88 { u32 z; s8 a, m_5; }; struct Ri_00d7ed88 { hkV_00d7ed88 m_0, m_16; u32 a, m_36; u32 b, c; }; struct Rs_00d7ed88 { u32 a; float m_4; }; struct Cl_00d7ed88; struct Si_00d7ed88 { hkV_00d7ed88 m_0, m_16; u32 m_32; }; struct Sh_00d7ed88 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void cr(const Si_00d7ed88& i, const Cl_00d7ed88& c, Rs_00d7ed88& r) const; }; struct Cl_00d7ed88 { const Sh_00d7ed88* m_0; u32 z; const Tf_00d7ed88* m_8; }; struct Fi_00d7ed88 { virtual void a0(); virtual void a1(); virtual hkBool_00d7ed88 en(const Ri_00d7ed88& i, const Cl_00d7ed88& c) const; }; struct Rc_00d7ed88 { u32 v; const Ri_00d7ed88* m_4; const Fi_00d7ed88* m_8; char* m_12; int m_16; u32 y[3]; Si_00d7ed88 m_32; float ad(const Hd_00d7ed88* h, int i); };
float Rc_00d7ed88::ad(const Hd_00d7ed88* h, int i) { const Cl_00d7ed88* c = (const Cl_00d7ed88*)((const char*)h + h->m_5); Rs_00d7ed88* r = (Rs_00d7ed88*)(m_12 + i * m_16); const Sh_00d7ed88* s = c->m_0; if (s) { const Ri_00d7ed88& in = m_4[i]; if (m_8->en(in, *c)) { const Tf_00d7ed88& t = *c->m_8; m_32.m_0.q = ri(t, vec_sub((*(const hkV_00d7ed88*)m_4).q, t.c3.q)); m_32.m_16.q = ri(t, vec_sub(in.m_16.q, t.c3.q)); m_32.m_32 = in.m_36; s->cr(m_32, *c, *r); } } return r->m_4; }
// as ._ZN11Rc_00d7ed882adEPK11Hd_00d7ed88i 00d7ed88
