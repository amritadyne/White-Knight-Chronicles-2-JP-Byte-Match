#include "wkc2.h"
#include <altivec.h>
#include <altivec.h>
static inline float FA_(float x) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }
static inline double FB_(double x) { double r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }
static inline float SQ_(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }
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
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern "C" float fn_00a77688(float); static inline float a3(float x) { return fn_00a77688(x); } static inline float ac(float x) { const float y = FA_(x); if (y >= 1.0f) return x > 0.0f ? 0.0f : 3.14159274f; return fn_00a77688(x); } struct Mt { u8 z[48]; hkV m_48; }; struct Sh { u32 z[6]; const Mt* m_24; }; struct Ci { hkV m_0, m_16; float m_32, m_36, m_40; u32 y; hkV m_48; float m_64, m_68; const Sh* m_72; float m_76, m_80; int m_84; float m_88, m_92, m_96, m_100, m_104; int m_108; hkBool m_112; }; struct CP { u32 z[4]; hkV m_16; u32 y[4]; const Sh* m_48; float m_52, m_56; u32 x; hkV m_64; float m_80, m_84, m_88, m_92, m_96; int m_100; float m_104, m_108, m_112; u32 w[12]; float m_164, m_168; int m_172; hkBool m_176; void gi(Ci& o) const; };
void CP::gi(Ci& o) const { o.m_0 = m_48->m_24->m_48; o.m_16 = m_16; o.m_72 = m_48; o.m_32 = m_52; o.m_36 = m_56; o.m_40 = m_92; o.m_48 = m_64; o.m_64 = m_80; o.m_68 = m_84; o.m_76 = m_88; o.m_80 = m_96; o.m_84 = m_100; o.m_88 = m_104; o.m_92 = m_108; o.m_96 = m_112; o.m_100 = ac(m_164); o.m_104 = m_168; o.m_108 = m_172; o.m_112 = m_176; }
// as ._ZNK2CP2giER2Ci 00ef6988