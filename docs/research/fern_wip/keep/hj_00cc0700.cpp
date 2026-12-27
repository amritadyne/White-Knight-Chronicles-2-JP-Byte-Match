#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
enum Rs { OK_, FAIL_ }; union UF { V4 q; float f[4]; }; extern const V4 g_0120e1d0; extern const vector unsigned char pA __asm__("lbl_01211680"); extern const vector unsigned char pB __asm__("lbl_01211690"); static inline V4 cr(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_nmsub(vec_perm(a, a, pB), vec_perm(b, b, pA), vec_madd(vec_perm(a, a, pA), vec_perm(b, b, pB), z)); } struct hkV4 : hkV { void cx(const hkV4& a, const hkV4& b) { q = cr(a.q, b.q); } }; struct M3 { hkV4 c[3]; float& at(int r, int k) { return c[k](r); } Rs invert(float e); void tr() { float t; t = at(0,1); at(0,1) = at(1,0); at(1,0) = t; t = at(0,2); at(0,2) = at(2,0); at(2,0) = t; t = at(1,2); at(1,2) = at(2,1); at(2,1) = t; } };
Rs M3::invert(float e) { const hkV4& c0 = c[0]; const hkV4& c1 = c[1]; const hkV4& c2 = c[2]; hkV4 r0; r0.cx(c1, c2); hkV4 r1; r1.cx(c2, c0); hkV4 r2; r2.cx(c0, c1); const V4 z = {0,0,0,0}; V4 m = vec_madd(c[0].q, r0.q, z); UF dt; dt.q = vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); if (e * e * e >= __builtin_fabsf(dt.f[0])) return FAIL_; V4 i = vec_re(dt.q); i = vec_madd(vec_nmsub(i, dt.q, g_0120e1d0), i, i); UF on; on.f[0] = 1.0f; V4 k = vec_splat(vec_madd(on.q, i, z), 0); c[0].q = vec_madd(r0.q, k, z); c[1].q = vec_madd(r1.q, k, z); c[2].q = vec_madd(r2.q, k, z); tr(); return OK_; }
// as ._ZN2M36invertEf 00cc0700