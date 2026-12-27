#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Ar0 { void rm(int s) __asm__("fn_00c86620"); }; template <class T> struct Aq : Ar0 { T* d; int n; int c; Aq(T* b, int k) : d(b), n(0), c(0x80000000 | k) {} ~Aq() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } void pb(const T& t) { if (n == (c & 0x3fffffff)) rm(sizeof(T)); d[n++] = t; } T& operator[](int i) { return d[i]; } }; template <class T, int K> struct Ip : Aq<T> { T b[K]; Ip() : Aq<T>(b, K) {} }; struct At { enum T { X = -1, Y = 23 }; u16 m_0_; T ty() const { return (T)m_0_; } u32 z[4]; const At* m_20; }; struct B; struct C; struct D; struct E; struct F; struct M { u32 z[4]; const At* m_16; }; struct A { u32 z[9]; const M* m_36; }; extern "C" { void fn_00e55208(const At*, const B&, float, const C&, D&, E&, F&); void fn_00e5533c(const At*, const B&, float, const C&, D&, E&, F&); void fn_00e557ac(const At*, const B&, float, const C&, D&, E&, F&); void fn_00e557f0(const At*, const B&, float, const C&, D&, E&, F&); }
void f(const A& a, const B& b, float t, const C& c, D& d, E& e, F& g) { const M* m = a.m_36; if (m->m_16) { Ip<const At*, 16> l; { const At* x = m->m_16; while (x->ty() > 22) { l.pb(x); x = x->m_20; } } const int k = l.n; for (int i = 0; i < k; i++) { const At* x = l[k - 1 - i]; switch (x->ty()) { case 23: fn_00e5533c(x, b, t, c, d, e, g); break; case 24: fn_00e55208(x, b, t, c, d, e, g); break; case 26: fn_00e557ac(x, b, t, c, d, e, g); break; case 28: fn_00e557f0(x, b, t, c, d, e, g); break; default: break; } } } }
// as ._Z1fRK1ARK1BfRK1CR1DR1ER1F 00e64ac0