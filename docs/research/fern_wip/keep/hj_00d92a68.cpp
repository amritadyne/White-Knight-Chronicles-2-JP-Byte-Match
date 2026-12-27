#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
extern const V4 g_0120e230; extern const V4 g_0120e1d0; extern const vector unsigned char g_01217800; extern const vector unsigned char g_012177f0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } struct hkVc { V4 q; float& operator()(int i) { return reinterpret_cast<float*>(this)[i]; } const float& operator()(int i) const { return reinterpret_cast<const float*>(this)[i]; } void nz() { const V4 z = {0,0,0,0}; V4 v = q; V4 r = isq(dt3(v, v)); q = vec_madd(v, vec_splat(r, 0), z); } void sub(const hkVc& a, const hkVc& b) { q = vec_sub(a.q, b.q); } void cr(const hkVc& a, const hkVc& b) { const V4 z = {0,0,0,0}; V4 x = vec_madd(vec_perm(a.q, a.q, g_012177f0), vec_perm(b.q, b.q, g_01217800), z); q = vec_nmsub(vec_perm(a.q, a.q, g_01217800), vec_perm(b.q, b.q, g_012177f0), x); } }; static inline float ab(float r) { return __fabsf(r); } static inline void pp(const hkVc& v, hkVc& o) { int m = 0; int o1 = 1; int o2 = 2; float a0 = ab(v(0)); float a1 = ab(v(1)); float a2 = ab(v(2)); if (a1 < a0) { o1 = 0; m = 1; a0 = a1; } if (a2 < a0) { o2 = m; m = 2; } { const V4 z = {0,0,0,0}; o.q = z; } o(o1) = v(o2); o(o2) = -v(o1); } static inline float mr() { float r = 0.01f; for (int i = 0; r < 1.1f; r += 0.01f, i++) { if (i >= 100) return r; } return 1.0f; } struct hkpShape : hkReferencedObject { u32 m_8; int m_12; hkpShape(int t) { m_8 = 0; m_12 = t; } }; struct hkpSphereRepShape : hkpShape { hkpSphereRepShape(int t) : hkpShape(t) {} virtual ~hkpSphereRepShape(); }; struct hkpConvexShape : hkpSphereRepShape { float m_16; hkpConvexShape(int t, float r) : hkpSphereRepShape(t), m_16(r) {} virtual ~hkpConvexShape(); }; struct hkpCylinderShape : hkpConvexShape { float m_20, m_24; u32 z_; hkVc m_32, m_48, m_64, m_80; static float s_v __asm__("g_014338d4"); hkpCylinderShape(const hkVc& a, const hkVc& b, float r, float p); virtual ~hkpCylinderShape(); }; hkpCylinderShape::hkpCylinderShape(const hkVc& a, const hkVc& b, float r, float p) : hkpConvexShape(2, p) { if (s_v < 0.0f) s_v = 1.0f - mr(); m_32 = a; m_48 = b; m_20 = r; const float t = m_16 + r; ((float*)&m_32.q)[3] = t; ((float*)&m_48.q)[3] = t; { hkVc d; d.sub(m_48, m_32); d.nz(); pp(d, m_64); m_64.nz(); m_80.cr(d, m_64); } m_24 = 0.8f; }
// as ._ZN16hkpCylinderShapeC2ERK4hkVcS2_ff 00d92a68