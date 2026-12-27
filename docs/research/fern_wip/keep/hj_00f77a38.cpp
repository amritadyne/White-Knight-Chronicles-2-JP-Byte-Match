#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const V4 g_0120e240; extern const VB g_012285a0, g_012285b0, g_012285c0; struct Qv { V4 q; void rd(const Qv& r, const Qv& v) { V4 w = vec_splat(r.q, 3); V4 c = vec_nmsub(vec_perm(r.q, r.q, g_012285b0), vec_perm(v.q, v.q, g_012285a0), vec_madd(vec_perm(r.q, r.q, g_012285a0), vec_perm(v.q, v.q, g_012285b0), z4())); V4 d = vec_splat(d3(v.q, r.q), 0); V4 x = vec_madd(v.q, vec_madd(w, w, g_0120e240), z4()); x = vec_madd(d, r.q, x); x = vec_madd(w, c, x); q = vec_add(x, x); } void qm(const Qv& a, const Qv& b) { V4 d = d3(a.q, b.q); V4 c = vec_nmsub(vec_perm(a.q, a.q, g_012285b0), vec_perm(b.q, b.q, g_012285a0), vec_madd(vec_perm(a.q, a.q, g_012285a0), vec_perm(b.q, b.q, g_012285b0), z4())); V4 x = vec_madd(b.q, vec_splat(a.q, 3), c); x = vec_madd(a.q, vec_splat(b.q, 3), x); V4 y = vec_sub(vec_madd(a.q, b.q, z4()), vec_splat(d, 0)); q = vec_sel(x, y, *(const __vector unsigned int*)&g_012285c0); } }; struct Qs { Qv t, r, s; void mu(const Qs& a, const Qs& b) { Qv x; x.rd(a.r, b.t); const V4 sc = vec_madd(a.s.q, b.s.q, z4()); t.q = vec_add(a.t.q, x.q); r.qm(a.r, b.r); s.q = sc; } }; struct Sk { u32 z; const s16* m_4; u32 y[2]; int m_16; }; struct Po { const Sk* m_0; const Qs* m_4; u32 z[2]; Qs* m_16; u32 y[2]; u32* m_28; u32 x[2]; hkBool m_40; void sy() { if (!m_40) { const int n = m_0->m_16; for (int i = 0; i < n; i++) { if (m_28[i] & 2) { const Qs& l = m_4[i]; const u32 p = m_0->m_4[i]; if (p != -1) { const Qs& q = m_16[p]; m_16[i].mu(q, l); } else { m_16[i] = l; } m_28[i] &= ~2; } } m_40.m_bool = 1; } } __attribute__((always_inline)) void fw_s(); };
inline void Po::fw_s()  { sy(); }
void f(u32 self) { ((Po*)self)->fw_s(); }
// as ._Z1fj 00f77a38
