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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const VB g_01222fa0, g_01222fb0; static inline V4 cr2(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_nmsub(vec_perm(a, a, g_01222fb0), vec_perm(b, b, g_01222fa0), vec_madd(vec_perm(a, a, g_01222fa0), vec_perm(b, b, g_01222fb0), z)); } struct Rb { u32 z[56]; struct { hkV y[6]; hkV m_96; hkV w[6]; hkV m_208; } m_224; hkV m_448; void pv(const hkV& p, hkV& o) const { o.q = vec_add(cr2(m_448.q, vec_sub(p.q, m_224.m_96.q)), m_224.m_208.q); } }; struct Cd { u32 z[4]; s8 m_16; u8 y[7]; u8 m_24; Rb* rb() const { return m_24 == 1 ? (Rb*)((char*)this + m_16) : 0; } }; struct Pt { hkV p, n; u32 k0, k1; float w() const { return ((const float*)&n)[3]; } const Cd* c; u32 k3; }; struct AC { u32 z[24]; float m_96; u32 y[4]; hkArray<Pt> m_116; int bm(const Pt& p); }; static inline V4 vl(const Pt& q) { const Cd* k = q.c; const V4 z = {0,0,0,0}; const Rb* r = k->rb(); if (r) { hkV o; r->pv(q.p, o); return o.q; } return z; } int AC::bm(const Pt& p) { int b = -1; float e = 0.1f; for (int i = 0; i < m_116.m_size; i++) { const Pt& q = m_116[i]; const float d = x0(d3(p.n.q, q.n.q)); const V4 va = vl(p); const V4 vb = vl(q); const V4 u = vec_sub(va, vb); const float l = x0(d3(u, u)); const float s = (1.0f - d) * (m_96 * m_96); const float w = p.w() - q.w(); const float t = s * 10.0f + l * 0.1f + w * w; if (t < e) { e = t; b = i; } } return b; }
// as ._ZN2AC2bmERK2Pt 00ef9538