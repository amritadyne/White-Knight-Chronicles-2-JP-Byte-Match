#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct Tf { hkV c[4]; }; struct Aa { hkV a, b; }; union UF { V4 q; float f[4]; }; static inline V4 sp(float f) { UF u; u.f[0] = f; return vec_splat(u.q, 0); } struct MS { u32 z[4]; int m_16; u32 y[3]; hkV m_32[8]; __attribute__((always_inline)) void fw_ga(const Tf& t, float r, Aa& o) const; };
static inline void tp(hkV* o, const Tf& t, const hkV& v) { V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, t.c[3].q); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); o->q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); }
inline void MS::fw_ga(const Tf& t0, float r, Aa& o)  const { hkV b[8]; { const Tf& t = t0; for (u32 i = m_16 - 1; i >= 0; i--) tp(&b[i], t, m_32[i]); } V4 mn = sp(3.40282e+38f); V4 mx = sp(-3.40282e+38f); for (int i = 0; i < m_16; i++) { const V4 w = vec_splat(m_32[i].q, 3); mn = vec_min(mn, vec_sub(b[i].q, w)); mx = vec_max(mx, vec_add(b[i].q, w)); } const V4 e = sp(r); o.a.q = vec_sub(mn, e); o.b.q = vec_add(mx, e); }
void f(const MS* self, const Tf& t0, float r, u32 o) { (self)->fw_ga(t0, r, *(Aa*)o); }
// as ._Z1fPK2MSRK2Tffj 00ddd020
