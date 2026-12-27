#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct hkTf { hkV c[4]; }; struct hkA { hkV mn, mx; }; static inline hkV vmin(const hkV& a, const hkV& b) { hkV r; r.q = vec_min(a.q, b.q); return r; } static inline hkV vmax(const hkV& a, const hkV& b) { hkV r; r.q = vec_max(a.q, b.q); return r; } static inline hkV vadd(const hkV& a, const hkV& b) { hkV r; r.q = vec_add(a.q, b.q); return r; } static inline hkV vsub(const hkV& a, const hkV& b) { hkV r; r.q = vec_sub(a.q, b.q); return r; } extern "C" void fn_00c8dfb4(hkV* o, const hkTf& t, const hkV& p); struct TS { u32 z[4]; float m_16; u32 y[3]; hkV m_32[3]; hkV m_80; void ab(const hkTf& t, float tol, hkA& o) const; };
void TS::ab(const hkTf& t, float tol, hkA& o) const { hkV a, b, c; union { float f[4]; V4 v; } u; u.f[0] = m_16 + tol; hkV r; r.q = vec_splat(u.v, 0); fn_00c8dfb4(&a, t, m_32[0]); fn_00c8dfb4(&b, t, m_32[1]); fn_00c8dfb4(&c, t, m_32[2]); o.mn = vmin(a, b); o.mx = vmax(a, b); o.mn = vmin(o.mn, c); o.mx = vmax(o.mx, c); { hkV p = vadd(o.mn, m_80); o.mn = vmin(o.mn, p); hkV q = vadd(o.mx, m_80); o.mx = vmax(o.mx, q); } o.mn = vsub(o.mn, r); o.mx = vadd(o.mx, r); }
// as ._ZNK2TS2abERK4hkTffR3hkA 00d93c40