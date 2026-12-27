// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de6998 { char m_bool; hkBool_00de6998() {} hkBool_00de6998(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de6998 { int m_finishing; };
struct hkThreadMemory_00de6998 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de6998* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de6998 {  virtual ~hkBaseObject_00de6998() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de6998 : hkBaseObject_00de6998 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00de6998() { m_referenceCount = 1; } hkReferencedObject_00de6998(const hkReferencedObject_00de6998&) { m_referenceCount = 1; }
    hkReferencedObject_00de6998(hkFinishLoadedObjectFlag_00de6998) {}
    virtual ~hkReferencedObject_00de6998() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de6998* b = static_cast<hkReferencedObject_00de6998*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de6998* b = static_cast<hkReferencedObject_00de6998*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de6998> struct hkArray_00de6998 { T_00de6998* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de6998() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de6998(hkFinishLoadedObjectFlag_00de6998) {}
  ~hkArray_00de6998() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de6998), 24); }
  T_00de6998& operator[](int i) { return m_data[i]; } const T_00de6998& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de6998* begin() { return m_data; }
  void pushBack(const T_00de6998& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de6998)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern const V4 g_0120e1d0, g_0120e230;
struct hkV_00de6998 { V4 q; void sub(const hkV_00de6998& a, const hkV_00de6998& b) { q = vec_sub(a.q, b.q); } float& w() { return ((float*)&q)[3]; }
 static inline V4 dot(V4 a) { const V4 z = {0,0,0,0}; V4 p = vec_madd(a, a, z); V4 b = vec_sld(p, p, 4); V4 c = vec_sld(p, p, 8); return vec_add(vec_add(p, c), b); }
 static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }
 float nl() { const V4 z = {0,0,0,0}; V4 l = dot(q); V4 i = isq(l); union { V4 q; float r[4]; } t; t.q = vec_madd(i, l, z); q = vec_madd(q, vec_splat(i, 0), z); return t.r[0]; }
 void am(float f, const hkV_00de6998& a) { const V4 z = {0,0,0,0}; union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_add(q, vec_madd(a.q, vec_splat(t.q, 0), z)); } };
struct Ry_00de6998 { hkV_00de6998 m_s, m_e; }; template <class X_00de6998> struct AX_00de6998 : hkArray_00de6998<X_00de6998> { X_00de6998* expandBy(int n) { int o = this->m_size; int s = n + o; if (s > (this->m_capacityAndFlags & 0x3fffffff)) { int c = (this->m_capacityAndFlags & 0x3fffffff) * 2; if (s >= c) c = s; fn_00c86700(this, c, sizeof(X_00de6998)); } this->m_size = s; return this->m_data + o; } };
extern "C" void fn_00c86700(void* a, int n, int e);
struct Sh_00de6998 : hkReferencedObject_00de6998 { u32 m_8; int m_12; Sh_00de6998(int t) : m_8(0), m_12(t) {} virtual void s0(); };
struct MR_00de6998 : Sh_00de6998 { AX_00de6998<Ry_00de6998> m_r; float m_28; MR_00de6998(const Ry_00de6998* r, int n, float d); virtual void m0(); };
MR_00de6998::MR_00de6998(const Ry_00de6998* r, int n, float d) : Sh_00de6998(24) { m_28 = d; Ry_00de6998* o = m_r.expandBy(n); for (int i = 0; i < n; i++) { o->m_s = r->m_s; o->m_e = r->m_e; hkV_00de6998 v; v.sub(o->m_e, o->m_s); o->m_s.w() = v.nl(); o->m_e.am(m_28, v); o++; r++; } }
// as ._ZN11MR_00de6998C1EPK11Ry_00de6998if 00de6998
// as ._ZN11MR_00de6998C2EPK11Ry_00de6998if 00de6c18
