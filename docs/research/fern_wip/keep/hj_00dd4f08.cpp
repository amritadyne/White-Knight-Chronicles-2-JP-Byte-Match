#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return 0 != m_bool; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Tf; extern "C" void fn_00c8dfb4(hkV& o, const Tf& t, const hkV& v); struct hkW : hkV { void s3(float f) { set(f, f, f, 0.0f); } void mi(const hkV& a) { q = vec_min(q, a.q); } void ma(const hkV& a) { q = vec_max(q, a.q); } void m2(const hkV& b, const hkV& a) { q = vec_min(b.q, a.q); } void M2(const hkV& b, const hkV& a) { q = vec_max(b.q, a.q); } }; struct Bb { hkW a, b; void em() { a.s3(3.40282e+38f); b.s3(-3.40282e+38f); } }; struct SM { u32 z[6]; hkArray<hkV> m_24; u32 y[6]; float m_60; void ga(const Tf& t, float r, u64 o_) const; };
void SM::ga(const Tf& t, float r, u64 o_) const { Bb& o = *(Bb*)(u32)o_; o.a.s3(3.40282e+38f); o.b.s3(-3.40282e+38f);  for (int i = 0; i < m_24.getSize(); i++) { hkV v; fn_00c8dfb4(v, t, m_24[i]); o.a.mi(v); o.b.ma(v); } __typeof__(m_60) b783 = m_60; const V4 k = spl(b783 + r); o.a.q = vec_sub(o.a.q, k); __typeof__(o.b)& b191 = o.b; __typeof__(o.b)& b221 = b191; __typeof__(o.b)& b691 = o.b; b691.q = vec_add(b221.q, k); }
// as ._ZNK2SM2gaERK2Tffy 00dd4f08
