#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct A; struct B; struct Mo { u16 m_0; u16 y[9]; Mo* m_20; int ty() const { return m_0; } }; struct M2 { u16 m_0; int ty() const { return m_0; } }; extern "C" { void fn_00e558c8(Mo& m, const A& a, const A& b, const A& c, const A& d, B& e); void fn_00e55438(Mo& m, const A& a, const A& b, const A& c, const A& d, B& e); void fn_00e552f8(Mo& m, const A& a, const A& b, const A& c, const A& d, B& e); void fn_00e55770(Mo& m, const A& a, const A& b, const A& c, const A& d, B& e); } struct Cn { u32 z[4]; Mo* m_16; }; struct GC { u32 z[9]; Cn* m_36; void ev(const A& a, const A& b, const A& c, const A& d, B& e); };
void GC::ev(const A& a, const A& b, const A& c, const A& d, B& e) { Mo* m0 = m_36->m_16; if (m0) for (Mo* m = (Mo*)(u32)m0; m->ty() > 22; ) { const int t = ((M2*)m)->m_0; switch (t) { case 24: fn_00e55438(*m, a, b, c, d, e); break; case 23: fn_00e55770(*m, a, b, c, d, e); break; case 28: fn_00e558c8(*m, a, b, c, d, e); break; case 26: fn_00e552f8(*m, a, b, c, d, e); break; } m = m->m_20; } }
// as ._ZN2GC2evERK1AS2_S2_S2_R1B 00e644c0