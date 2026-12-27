#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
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
struct Ro { hkV a, b, c; }; struct Tr { Ro r; hkV t; void id() { { hkV& x = r.a; hkV& y = r.b; hkV& z = r.c; V4 k = {0,0,0,0}; x.q = k; y.q = k; z.q = k; x(0) = 1.0f; y(1) = 1.0f; z(2) = 1.0f; } t.zero(); } }; struct Cd { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual int ty() const; }; struct C1 : Cd { u32 z[7]; hkV m_32[4]; const hkV& gt(int i) const { const hkV* p = m_32; return p[i]; } }; struct C2 : Cd { u32 z[7]; Tr m_32[4]; const Tr& gt(int i) const { const Tr* p = m_32; return p[i]; } }; struct C3 : Cd { u32 z[5]; const Cd* m_24; }; extern "C" const Cd* fn_00e655dc(const Cd& c); void g0(const Cd& c, int i, Tr& o) __asm__("fn_00df1760") __attribute__((visibility("hidden")));
void f(const Cd& c, int i, Tr& o) {  o.id(); switch (c.ty()) { case 0: case 8: case 15: o.t = ((const C1*)(const char*)((const hkV*)&c + i))->m_32[0]; break; case 1: case 2: case 6: case 7: case 9: case 14: o = ((const Tr*)((const char*)&c + 32))[i]; break; case 3: case 4: case 5: case 10: case 11: break; case 13: g0(*fn_00e655dc(c), i, o); break; case 12: g0(*((const C3&)c).m_24, i, o); break; } }
// as ._Z1fRK2CdiR2Tr 00df1760