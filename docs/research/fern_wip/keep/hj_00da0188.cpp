#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline float d3(const V4& a, const V4& b) { V4 m = vec_madd(a, b, z4()); union { V4 q; float f[4]; } u; u.q = vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); return u.f[0]; }  static inline float ds(const hkV& a, const hkV& b) { V4 d = vec_sub(a.q, b.q); return d3(d, d); } static inline int fi(const hkV* o, const hkV& c) { for (int k = 0; k < 2; k++) if (ds(o[k], c) == 0.0f) return k; return -1; } static inline bool fj(const hkV* o, const hkV& c, int* ix, int j) { for (int k = 0; k < 2; k++) if (ds(o[k], c) == 0.0f) { ix[k] = j; return true; } return false; } static inline void st(hkV* o, const hkV& a, const hkV& b, const hkV& c) { o[0] = a; o[1] = b; o[2] = c; } struct Al3 { hkV* d; int n; Al3(hkV* p) : d(p), n(0) {} void pb(const hkV& v) { d[n++] = v; } }; static inline void c1(hkV& d, const hkV& s) { d = s; } static inline void c2(hkV* o, int k, const hkV* t, int i) { o[k] = t[i]; }
int f(const hkV* t, const hkV* p, int i, hkV* o, int* ix) { c1(o[0], t[i % 3]); c1(o[1], t[(i + 1) % 3]); c1(o[2], t[(i + 2) % 3]); int n = 3; for (int j = 0; j < 3; j++) { int k; const hkV& c = p[j]; for (k = 0; k < 2; k++) { if (ds(o[k], c) == 0.0f) { ix[k] = j; goto nx; } } o[n++] = c; nx: ; }  return n; }
// as ._Z1fPK3hkVS1_iPS_Pi 00da0188