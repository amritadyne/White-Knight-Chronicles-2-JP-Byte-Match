#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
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
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (0x3fffffff & m_capacityAndFlags)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_data[i] = m_data[m_size]; m_size--; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Pt { u8 a; u8 m_1; u8 y[94]; }; struct Ts { u8 a; u8 m_1; hkV b __attribute__((aligned(16))); hkV c[4]; }; struct Sz { u8 a; u8 m_1; u8 y[62]; }; struct Bs : hkBaseObject { u16 a, b; Bs() {} virtual ~Bs() {} }; struct Sh : Bs { u32 m_8; u32 m_12; Sh(hkFinishLoadedObjectFlag f) { if (f.m_finishing) m_12 = 0; } virtual ~Sh() {} virtual void s0(); }; struct Co { virtual ~Co() {} virtual void c0(); }; struct SC : Sh, Co { hkBool m_20; u8 m_21; SC(hkFinishLoadedObjectFlag f) : Sh(f) { if (f.m_finishing) { m_12 = 7; m_21 = 3; } } virtual ~SC() {} virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); }; struct Ar { Pt* d; int n; int c; Ar(hkFinishLoadedObjectFlag) {} }; struct A2 { Sz* d; int n; int c; A2(hkFinishLoadedObjectFlag) {} }; struct Em { V4 v[6]; Em& operator=(const Em& o) { for (int i = 0; i < 6; i++) v[i] = o.v[i]; return *this; } Em(hkFinishLoadedObjectFlag) {} }; struct MS : SC { u32 y[2]; Em m_32; u32 x[13]; Ar m_180; A2 m_192; MS(hkFinishLoadedObjectFlag f); virtual ~MS() {} virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); };
MS::MS(hkFinishLoadedObjectFlag f) : SC(f), m_32(f), m_180(f), m_192(f) { __typeof__(m_180) b560 = m_180; if (f.m_finishing) { m_21 = 1; for (int i = 0; i < b560.n; i++) { Pt& p = m_180.d[i]; if (p.m_1 == 0) p.m_1 = 1; } for (int i = 0; i < m_192.n; i++) { Sz& p = m_192.d[i]; if (p.m_1 == 0) p.m_1 = 1; } } if (1 == m_180.n) { m_32 = *(const Em*)m_180.d; m_180.d = (Pt*)&m_32; } m_12 = 14; }
// as ._ZN2MSC1E24hkFinishLoadedObjectFlag 00d82d90