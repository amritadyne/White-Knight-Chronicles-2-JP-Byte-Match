#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { virtual ~hkReferencedObject_L0() {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { virtual ~hkReferencedObject_L1() {} }; struct hkReferencedObject : hkReferencedObject_L1 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct hkV; static inline V4 ld(const hkV& a); static inline V4 sp(float f) { union { V4 q; float r[4]; } t; t.r[0] = f; return vec_splat(t.q, 0); }
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void setAll(float f) { union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_splat(t.q, 0); } void sub(const hkV& a, const hkV& b) { q = vec_sub(a.q, b.q); } void add(const hkV& a, const hkV& b) { q = vec_add(a.q, b.q); } void set(float a, float b, float c, float d = 0) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; }
 void mul(const hkV& a, const hkV& b) { const V4 z = {0,0,0,0}; q = vec_madd(a.q, b.q, z); } void mulf(float f) { hkV t; t.setAll(f); mul(*this, t); } void mulf2(float f, const hkV& a) { hkV t; t.setAll(f); mul(t, a); } void mulf3(float f) { hkV t; t.setAll(f); mul(t, *this); } };
static inline V4 ld(const hkV& a) { return vec_ld(0, (const float*)&a); }
struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct Cx : Sh { float m_16; Cx(int t, float r) : Sh(t), m_16(r) {} virtual void s1(); };
struct Ab { hkV m_min, m_max; void he(hkV& o) const { o.sub(m_max, m_min); o.mulf(0.5f); } void ce(hkV& o) const { o.add(m_max, m_min); o.mulf(0.5f); } };
struct FV { V4 a, b, c; }; template <class X> struct Ax { X* d; int n; int c; Ax(X* p, int s) : d(p), n(s), c(0x80000000 | s) {} };
struct CS : Cx { hkV m_h; hkV m_c; Ax<FV> m_r; int m_nv; Ax<hkV> m_p; void* m_92; CS(FV* rv, int nv, hkV* pl, int np, const Ab& ab, float r); virtual void s2(); };
CS::CS(FV* rv, int nv, hkV* pl, int np, const Ab& ab, float r) : Cx(6, r), m_r(rv, ((nv + 3) & ~3) / 4), m_nv(nv), m_p(pl, np), m_92(0) { ab.he(m_h); ab.ce(m_c); }
// as ._ZN2CSC1EP2FViP3hkViRK2Abf 00d8e1e4