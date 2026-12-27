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
struct hW : hkV { float& operator[](int i) { return ((float*)this)[i]; } const float& operator[](int i) const { return ((const float*)this)[i]; } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const V4 g_0120e230, g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } typedef __vector unsigned char VB; extern const VB g_01220450, g_01220460; extern const hkV g_015571d0; static inline float fab(float x) { return __builtin_fabsf(x); } static inline void cpv(const hW& v, hW& o) { int min = 0; int ok1 = 1; int ok2 = 2; float a0 = fab(v[0]); float a1 = fab(v[1]); float a2 = fab(v[2]); if (a1 < a0) { ok1 = 0; min = 1; a0 = a1; } if (a2 < a0) { ok2 = min; min = 2; } o.q = z4(); o[ok1] = v[ok2]; o[ok2] = -v[ok1]; } struct Cb { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void gt(float t, hW& o) const; }; struct Cu : Cb { u32 z[3]; hW m_16; __attribute__((always_inline)) void fw_gb(float t, hW& o) const; const hW& tv() const { return m_16; } const hkV* tp() const { return &m_16; } }; static inline void gg(const Cb& c, float t, hW& d) { c.gt(t, d); } static inline void crs(hW& o, const hW& a_, const hW& b_) { V4 a = a_.q, b = b_.q; V4 x = vec_madd(vec_perm(a, a, g_01220450), vec_perm(b, b, g_01220460), z4()); o.q = vec_nmsub(vec_perm(a, a, g_01220460), vec_perm(b, b, g_01220450), x); }
inline void Cu::fw_gb(float t, hW& o)  const { hW d; ((const Cb*)this)->gt(t, d); if (!(x0(dt3(d.q, g_015571d0.q)) < 0.98f)) cpv(d, o); else { crs(o, d, m_16); } o.q = vec_madd(o.q, vec_splat(isq(dt3(o.q, o.q)), 0), z4()); }
void f(u32 self, float t, hW& o) { ((const Cu*)self)->fw_gb(t, o); }
// as ._Z1fjfR2hW 00e58728
