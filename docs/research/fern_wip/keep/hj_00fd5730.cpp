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
static inline int mxx(int a, int b) { return a > b ? a : b; } static inline int mxr(const int& a, const int& b) { return a > b ? a : b; } struct Ca { char* d; int n; int c; void rr(int k, int s) __asm__("fn_010571c4"); void rv(int k, int s) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = 2 * o; rr(k < c2 ? c2 : k, s); } } void ss(int k, int s) { rv(k, s); n = k; } }; struct Aa { hkV a, b; Aa() {} Aa(const Aa& o) : a(o.a), b(o.b) {} void operator=(const Aa& o) { a = o.a; b = o.b; } }; struct Ci { int m_0; u8 m_4; hkBool m_5; u8 y[10]; Aa m_16; }; struct Nd { int m_0, m_4; }; struct Cb : Ca { Cb() { d = 0; n = 0; c = 0x80000000; } }; struct W3249_m_0_0 : Cb { W3249_m_0_0() {} }; struct W3249_m_0_1 : W3249_m_0_0 { W3249_m_0_1() {} }; struct SP { W3249_m_0_1 m_0; int m_12; int m_16, m_20, m_24; Cb m_28; Aa m_48; SP(const Ci& i); void rs() { const int k = mxx(m_20 + m_24, 2); Ca& a = m_0; a.ss(k, 8); { Nd& q = *(Nd*)a.d; q.m_4 = 0;  q.m_0 = 0x7fffffff; } ((Nd*)a.d)[0].m_0 = 0x7fffffff; ((Nd*)a.d)[1].m_0 = 0x7fffffff; } };
SP::SP(const Ci& i) : m_12(-1), m_48(i.m_16) { m_20 = i.m_5 ? i.m_0 * 2 + 8 : i.m_0 * 2; { int q = 0; const int d = i.m_4; const int n = i.m_0; if (d) q = n / d; m_24 = q; } rs(); m_16 = i.m_0; m_28.ss(m_16, 16); }
// as ._ZN2SPC1ERK2Ci 00fd5730