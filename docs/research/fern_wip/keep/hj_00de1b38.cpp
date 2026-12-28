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
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct hkV { V4 q; }; struct R0 { virtual void a0(); virtual void a1(); virtual void a2(); u16 m_4; u16 m_6; R0() : m_6(1) {} }; struct Sp_L0 : R0 { }; struct Sp : Sp_L0 { u32 m_8; int m_12; Sp(int t) : m_8(0), m_12(t) {} virtual void a3(); }; struct Hs : Sp { Hs() : Sp(13) {} virtual void a4(); }; struct Sh : Hs { int m_16, m_20; float m_24; u8 m_28, m_29; hkV m_32, m_48, m_64, m_80; Sh(int) {} virtual void b5() const; virtual void b6() const; virtual void b7() const; virtual void b8() const; virtual void b9() const; virtual void b10() const; virtual void b11() const; virtual void b12() const; virtual void b13() const; virtual float gh(int x, int z) const; virtual hkBool tf() const; }; extern "C" void fn_00c86700(void*, int, int); template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} void r(int, int) __asm__("fn_00c86700"); void rs(int k) { const int o = cap & 0x3fffffff; if (k > o) { const int c2 = 2 * o; r(k < c2 ? c2 : k, sizeof(T)); } } void ss(int k) { rs(k); n = k; } }; struct St : Sh { Hk<float> m_96; hkBool m_108; St(const Sh* h); virtual void b5() const; };
__attribute__((always_inline)) inline St::St(const Sh* h) : Sh(0) { m_16 = h->m_16; m_29 = 0; m_20 = h->m_20; m_108 = h->tf(); m_24 = h->m_24; m_32 = h->m_32; m_48 = h->m_48; m_64 = h->m_64; m_80 = h->m_80; Hk<float>* const pa = &m_96; Hk<float>& a = *pa; a.ss(m_16 * m_20); for (int z = 0; z < m_20; z++) for (int x = 0; x < m_16; x++) a.d[z * m_16 + x] = h->gh(x, z); }
void f(St* self, const Sh* h) { ::new ((void*)(self)) St(h); }
// as ._Z1fP2StPK2Sh 00de1b38
