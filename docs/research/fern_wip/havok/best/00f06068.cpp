#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; enum Rs2 { S0, S1 }; struct Tr; struct M3 { hkV a, b, c; }; struct Ou { float m_0, m_4; hkV m_16; M3 m_32; }; struct Fl { u8 b; u8 z[15]; Fl() __asm__("fn_00d317d0"); }; struct Sx { u32 z[8]; Sx() __asm__("fn_00d39630"); ~Sx() __asm__("fn_00d37160"); void go(const Tr& t, const Fl& f) __asm__("fn_00d522b0"); int st() const __asm__("fn_00d31838"); void ex(float d) __asm__("fn_00d65c90"); void rs() __asm__("fn_00d446b0"); float ds() const __asm__("fn_00d38f80"); const hkV& nm() const __asm__("fn_00d390cc"); const M3& rt() const __asm__("fn_00d39218"); } __attribute__((aligned(16))); extern const float g_0141e160[]; extern float g_014338c0; Rs2 f(const Tr& t, float d, Ou& o) { Sx s; Fl fl; fl.b = 1; s.go(t, fl); Rs2 ok = (Rs2)1; if (s.st() != -1) { const float eps = g_0141e160[6] * 100.0f; const float r = g_014338c0; if (d > 0.0f) s.ex(d); if (s.st() == 3) s.rs(); float x = r / 5.0f; while (s.st() != 3 || s.ds() < eps) { s.go(t, fl); s.ex(x); if (s.st() == 3) s.rs(); x *= 2.0f; } o.m_16 = s.nm(); o.m_32 = s.rt(); o.m_0 = s.ds(); o.m_4 = 1.0f; ok = (Rs2)0; } return ok; }
// as ._Z1fRK2TrfR2Ou 00f06068