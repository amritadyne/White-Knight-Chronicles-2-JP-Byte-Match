#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 spl(float f) { union { float r[4]; V4 q; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Tf { hkV c[4]; }; struct Rb { u32 z[56]; struct Mo { u32 y[4]; hkV c[3]; } m_224; char w[448 - 288]; hkV pad; }; struct Tf2 { hkV c[4]; }; struct Dc { u32 z[12]; hkV m_48, m_64; }; struct VI { u32 z[6]; Rb* m_24; const Dc* m_28; }; struct Fo { hkV f, t; }; struct DA { u32 z[7]; hkV m_32; virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual float dg(float v); virtual float lf(float v); void ua(float dt, const VI& v, Fo& o); }; extern "C" float fn_010571a4(void* m); static inline V4 ro(const hkV* c, const hkV& v_) { const V4 v = vec_ld(0, (const V4*)&v_); V4 r = vec_madd(vec_splat(v, 0), c[0].q, z4()); r = vec_madd(vec_splat(v, 1), c[1].q, r); return vec_madd(vec_splat(v, 2), c[2].q, r); } void DA::ua(float dt, const VI& v, Fo& o) { const Dc& d = *v.m_28; Rb* b = v.m_24; hkV up, fw; const hkV& dq = d.m_64; const hkV& uq = d.m_48; const Tf2& tf = *(const Tf2*)b->m_224.c; fw.q = ro(tf.c, dq); up.q = ro(tf.c, uq); const float s = x0(d3(*(const V4*)((const char*)b + 432), fw.q)); const float a = dg(s); const float l = lf(s); hkV f; f.q = vec_madd(fw.q, spl(a), z4()); f.q = vec_madd(up.q, spl(l), f.q); o.f = f; const float m = fn_010571a4(&b->m_224); o.f.q = vec_madd(m_32.q, spl(m), o.f.q); o.t.q = z4(); }
// as ._ZN2DA2uaEfRK2VIR2Fo 00f53648