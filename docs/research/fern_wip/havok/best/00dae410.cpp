#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); (b->m_memSizeAndFlags) = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; u32 m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Fi { u16 v[4]; u8 m_8, m_9; u16 a : 4; u16 b : 4; u16 c : 8; void fl() { { const u8 t = m_8; m_8 = m_9; m_9 = t; } { const u16 t = a; a = b; b = t; } const int k = m_8 + m_9 - 1; { const u16 t = v[0]; v[0] = v[k]; v[k] = t; } if ((m_8 & m_9) == 2) { const u16 t = v[1]; v[1] = v[2]; v[2] = t; } } }; struct Pt { V4 m_0; V4 m_16; u32 m_32[4]; void fl() { const V4 s = {-0.0f, -0.0f, -0.0f, 0.0f} ; m_16 = vec_xor(m_16, s); m_0 = vec_madd(m_16, vec_splat(m_16, 3), m_0); } }; struct Ou { Pt* m_0; u32 a[3]; Pt m_16[64]; u32 y[8]; V4 m_3120; float m_3136; u32 x[7]; Fi m_3168; }; struct Bo; struct In; struct Ag { void pr(const Bo& a, const Bo& b, const In& i, Ou& o); void pi(const Bo& a, const Bo& b, const In& i, Ou& o) __asm__("fn_00da8d28"); };
void Ag::pr(const Bo& a, const Bo& b, const In& i, Ou& o) { Pt* p = o.m_0; const float t = o.m_3136; pi(b, a, i, o); while (p < o.m_0) { p->fl(); p++; } if (o.m_3136 != t) { const V4 s = {-0.0f, -0.0f, -0.0f, 0.0f}; o.m_3120 = vec_xor(o.m_3120, s); o.m_3168.fl(); } }
// as ._ZN2Ag2prERK2BoS2_RK2InR2Ou 00dae410