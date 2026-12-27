#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    unsigned short m_memSizeAndFlags; unsigned short m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (unsigned short)n; return b; }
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
  void pushBack(const T& t) { if (m_size == (0x3fffffff & m_capacityAndFlags)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[3] = d; q = t.q; t.r[2] = c; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct hkQ { V4 q; void sa(const hkV& a, float t) __asm__("fn_01057284"); }; struct Qs { hkV m_0; hkQ m_16; hkV m_32; void sl(float s) { union { V4 q; float f[4]; } u; u.f[0] = s; m_32.q = vec_splat(u.q, 0); } }; static inline void in(hkV& s, const hkV& a, const hkV& b, float r) { union { V4 q; float f[4]; } u; u.f[0] = r; const V4 k = vec_splat(u.q, 0); const V4 j = vec_sub((V4){1.0f,1.0f,1.0f,1.0f}, k); s.q = vec_madd(k, b.q, vec_madd(j, a.q, z4())); } struct RF { unsigned int z[4]; hkV m_16, m_32; float m_48; hkV* m_52; int m_56; void gt(float t, Qs& o) const; };
void RF::gt(float t, Qs& o) const { hkV s;  const int n = m_56; if (t >= m_48) { s = m_52[n - 1]; } else if (t < 0.0f) { s = m_52[0]; } else { const float f = t / (m_48 / (float)(n - 1)); const int i = (int)f; const V4 a = m_52[i].q; const V4 b = m_52[i + 1].q; const float r = f - (float)i; in(s, (const hkV&)a, (const hkV&)b, r); }  o.m_0 = s; o.m_16.sa(m_16, s(3)); o.sl(1.0f); }
// as ._ZNK2RF2gtEfR2Qs 00f963d8