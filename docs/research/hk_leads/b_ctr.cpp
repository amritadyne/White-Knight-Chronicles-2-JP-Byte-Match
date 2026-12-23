// for: d8b168 d91638
#include "wkc2.h"
struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct hkBaseObject { virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkThreadMemory { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    virtual ~hkReferencedObject() {}
    void* operator new(unsigned int n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(hkThreadMemory__s_threadMemoryInstance->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void operator delete(void* p) {}
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkStreamReader : hkReferencedObject { };
enum Ty { TA, TB, TC };
struct TM2 { void dealloc(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeChunk(void* p, int n, int c) __asm__("fn_00c90708"); };
#define TMI ((TM2*)hkThreadMemory__s_threadMemoryInstance)
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
extern "C" void fn_00c8f930(void* mem, void* p, int n, int cls); extern "C" void* fn_00c8f588(void* mem, int n, int cls); extern "C" void fn_00c90708(void* mem, void* p);

extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_cap;
  hkArray() : m_data(0), m_size(0), m_cap(0x80000000) {}
  hkArray(T* p, int n, int c) : m_data(p), m_size(n), m_cap(c | 0x80000000) {}
  ~hkArray() { if ((m_cap & 0x80000000) == 0) fn_00c8f930(tls_r.f_0, m_data, (m_cap & 0x3fffffff) * sizeof(T), 24); }
  void pushBack(const T& t) { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  T& expandOne() { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T* p = m_data + m_size; m_size++; return *p; } };
template <class T, int N> struct hkInplaceArray : hkArray<T> { T m_st[N]; hkInplaceArray() : hkArray<T>(m_st, 0, N) {} };
struct hkCS { int x[3]; hkCS(); ~hkCS(); };
extern "C" void fn_00cb8350(void* s); extern "C" void fn_00cb8e40(void* s);

struct RO : hkReferencedObject { void addReference() const __asm__("fn_00c91ca4"); };
typedef __vector float V4;
struct HV { V4 q; void setAdd4(const HV& a, const HV& b) { q = vec_add(a.q, b.q); } void setAll(float a) { union { V4 q; float r[4]; } t; t.r[0] = a; q = vec_splat(t.q, 0); }
 void setMul4(float r, const HV& v) { HV t; t.setAll(r); const V4 z = {0, 0, 0, 0}; q = vec_madd(@{v.q, t.q@|t.q, v.q@}, z); }
 void setMulB(float r, const HV& v) { setAll(r); const V4 z = {0, 0, 0, 0}; q = vec_madd(@{v.q, q@|q, v.q@}, z); }
 void mul4(float r) { HV t; t.setAll(r); const V4 z = {0, 0, 0, 0}; q = vec_madd(@{q, t.q@|t.q, q@}, z); } void mulv(const HV& t) { const V4 z = {0, 0, 0, 0}; q = vec_madd(q, t.q, z); } };
//BODY
struct S_@A { char p[32]; HV a; HV b; };
void fn_@A(const S_@A* s, HV* o)
{
    HV c; c.setAdd4(@{s->a, s->b@|s->b, s->a@});
    @{o->setMul4(0.5f, c);@|HV r; r.setMulB(0.5f, c); *o = r;@|o->setMulB(0.5f, c);@|c.mul4(0.5f); *o = c;@|HV h; h.setAll(0.5f); *o = c; o->mulv(h);@|HV r; r.setMul4(0.5f, c); *o = r;@}
}
