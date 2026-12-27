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
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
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
extern const V4 g_0120e1d0, g_0120e230;
struct hkV { V4 q; void sub(const hkV& a, const hkV& b) { q = vec_sub(a.q, b.q); } float& w() { return ((float*)&q)[3]; }
 static inline V4 dot(V4 a) { const V4 z = {0,0,0,0}; V4 p = vec_madd(a, a, z); V4 b = vec_sld(p, p, 4); V4 c = vec_sld(p, p, 8); return vec_add(vec_add(p, c), b); }
 static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }
 float nl() { const V4 z = {0,0,0,0}; V4 l = dot(q); V4 i = isq(l); union { V4 q; float r[4]; } t; t.q = vec_madd(i, l, z); q = vec_madd(q, vec_splat(i, 0), z); return t.r[0]; }
 void am(float f, const hkV& a) { const V4 z = {0,0,0,0}; union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_add(q, vec_madd(a.q, vec_splat(t.q, 0), z)); } };
struct Ry { hkV m_s, m_e; }; template <class X> struct AX : hkArray<X> { X* expandBy(int n) { int o = this->m_size; int s = n + o; if (s > (this->m_capacityAndFlags & 0x3fffffff)) { int c = (this->m_capacityAndFlags & 0x3fffffff) * 2; if (s >= c) c = s; fn_00c86700(this, c, sizeof(X)); } this->m_size = s; return this->m_data + o; } };
extern "C" void fn_00c86700(void* a, int n, int e);
struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); };
struct MR : Sh { AX<Ry> m_r; float m_28; MR(const Ry* r, int n, float d); virtual void m0(); };
MR::MR(const Ry* r, int n, float d) : Sh(24) { m_28 = d; Ry* o = m_r.expandBy(n); for (int i = 0; i < n; i++) { o->m_s = r->m_s; o->m_e = r->m_e; hkV v; v.sub(o->m_e, o->m_s); o->m_s.w() = v.nl(); o->m_e.am(m_28, v); o++; r++; } }
// as ._ZN2MRC1EPK2Ryif 00de6998
// as ._ZN2MRC2EPK2Ryif 00de6c18
