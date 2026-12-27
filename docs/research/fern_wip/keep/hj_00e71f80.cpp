#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Ob { u32 z[4]; hkBool f[1]; }; template<class T> struct At { T* d; int n; int c; void pv(T t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void ps(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); int& i = n; n = i + 1; *(&d[i]) = t; } void pr(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } T& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } T& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } }; struct Cm { u32 z[4]; At<hkV> m_16; At<int> m_28; }; struct Pb { u32 a; Cm* m_4; u32 b[2]; u8 m_16[4]; int ad(u64 v_, Ob* o); int a2(const hkV& v, Ob* o) { m_4->m_28.pv(5); m_4->m_28.pv((int)o); const int j = (int)o + 16; const int i = m_4->m_16.n; m_4->m_16.pr(v); u8* p = (u8*)this; p[j] = 1; p[j + 3] = 1; return i;  } };
int Pb::ad(u64 v_, Ob* o) { const hkV& v = *(const hkV*)(u32)v_; return a2(v, o); }
// as ._ZN2Pb2adEyP2Ob 00e71f80
