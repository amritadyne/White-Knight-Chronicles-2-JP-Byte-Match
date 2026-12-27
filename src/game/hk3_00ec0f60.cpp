// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ec0f60 { char m_bool; hkBool_00ec0f60() {} hkBool_00ec0f60(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ec0f60 { int m_finishing; };
struct hkThreadMemory_00ec0f60 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ec0f60* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ec0f60 {  virtual ~hkBaseObject_00ec0f60() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ec0f60 : hkBaseObject_00ec0f60 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ec0f60() { m_referenceCount = 1; } 
    hkReferencedObject_00ec0f60(hkFinishLoadedObjectFlag_00ec0f60) {}
    virtual ~hkReferencedObject_00ec0f60() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ec0f60* b = static_cast<hkReferencedObject_00ec0f60*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ec0f60* b = static_cast<hkReferencedObject_00ec0f60*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ec0f60> struct hkArray_00ec0f60 { T_00ec0f60* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ec0f60() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ec0f60(hkFinishLoadedObjectFlag_00ec0f60) {}
  ~hkArray_00ec0f60() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ec0f60), 24); }
  T_00ec0f60& operator[](int i) { return m_data[i]; } const T_00ec0f60& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ec0f60* begin() { return m_data; }
  void pushBack(const T_00ec0f60& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ec0f60)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00ec0f60 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } extern const vector unsigned char pA __asm__("lbl_01221c70"); extern const vector unsigned char pB __asm__("lbl_01221c80"); static inline V4 cr(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 x0 = vec_perm(a, a, pA), y1 = vec_perm(b, b, pB), x1 = vec_perm(a, a, pB), y0 = vec_perm(b, b, pA); return vec_nmsub(x1, y0, vec_madd(x0, y1, z)); } struct hkW_00ec0f60 : hkV_00ec0f60 { void sb(const hkV_00ec0f60& a, const hkV_00ec0f60& b) { q = vec_sub(a.q, b.q); } void cx(const hkV_00ec0f60& a, const hkV_00ec0f60& b) { q = cr(a.q, b.q); } float d3(const hkV_00ec0f60& a) const { return x0(dt3(q, a.q)); } void nz() { const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } }; struct Tr_00ec0f60 { hkW_00ec0f60 m_0; const hkV_00ec0f60* m_16; u32 a[3]; const hkV_00ec0f60* m_32; u32 b[3]; const hkV_00ec0f60* m_48; u32 c[3]; float m_64; void cp(); };
void Tr_00ec0f60::cp() { const V4 z = {0,0,0,0}; hkW_00ec0f60 a; a.sb(*m_16, *m_32); hkW_00ec0f60 b; b.sb(*m_32, *m_48); m_0.cx(a, b); m_0.nz(); m_64 = m_0.d3(*m_16); }
// as ._ZN11Tr_00ec0f602cpEv 00ec0f60
