#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline void se(hkV& v, float x, float y, float z, float w) { v.q = (V4){x, y, z, w}; } static inline void s3(hkV& v, float x, float y, float z) { union { V4 q; struct { float a, b, c; int d; } s; } u; u.s.a = x; u.s.b = y; u.s.c = z; u.s.d = 0; v.q = u.q; } static inline void vs(V4 v, hkV* p) { vec_st(v, 0, (V4*)p); } static inline V4 vl(const hkV* p) { return vec_ld(0, (const V4*)p); } static inline void ss(hkV& v, float x, float y, float z) { union { V4 q; float f[4]; int k[4]; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.k[3] = 0; vs(u.q, &v); } struct Tf { hkV c[4]; }; struct Aa { hkV a, b; }; struct Sh { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void ga(const Tf& t, float r, Aa& o) const; }; struct Pm { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual u32 fk() const; virtual u32 nk(u32 k) const; virtual const Sh* cs(u32 k, char* b) const; __attribute__((always_inline)) void fw_ga(const Tf& t, float r, Aa& o) const; };
inline void Pm::fw_ga(const Tf& t, float r, Aa& o)  const { hkV* m = &o.b; ss(o.a, 3.40282e+38f, 3.40282e+38f, 3.40282e+38f); ss(*m, -3.40282e+38f, -3.40282e+38f, -3.40282e+38f); char b[256] __attribute__((aligned(16))); for (u32 k = fk(); k != 0xffffffff; k = nk(k)) { const Sh* s = cs(k, b); Aa z; s->ga(t, r, z); o.a.q = vec_min(vl(&o.a), vl(&z.a)); vs(vec_max(vl(m), vl(&z.b)), m); } }
void f(const Pm* self, const Tf& t, float r, u64 o) { (self)->fw_ga(t, r, *(Aa*)(u32)o); }
// as ._Z1fPK2PmRK2Tffy 00ddb1d8
