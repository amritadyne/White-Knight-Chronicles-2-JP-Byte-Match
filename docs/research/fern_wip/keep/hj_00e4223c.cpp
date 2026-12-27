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
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)e <= (u32)m_28) { m_16 = e; return r; } return (char*)al(n); } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" { void fn_010571c4(void* a, int n, int s); void fn_010572f4(void* a, int s); } template <class T> struct Ar { T* d; int n; int c; Ar() { d = 0; n = 0; c = 0x80000000; } ~Ar() { if (c >= 0) tls_m->dc(d, c * sizeof(T), 24); } void rv(int k) { const int q = c & 0x3fffffff; if (q < k) { const int m = q * 2; fn_010571c4(this, k < m ? m : k, sizeof(T)); } } void ss(int k) { rv(k); n = k; } void sf(int k, T f) { rv(k); for (int i = n; i < k; i++) d[i] = f; n = k; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = t; } }; template <class T> struct La : Ar<T> { T* s; La(int k) { T* q = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); this->d = q; s = q; this->c = k | 0x80000000; } ~La() { tls_m->rl(s); } }; struct Pr { u32 a, b; }; struct Ph { u32 z[4]; struct Cl { void* m_0; u32 y[4]; u32 m_20; } m_16; }; struct Bp { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ro(u32* h, La<Pr>& o); }; extern "C" void fn_01056c44(void* f, Pr* p, int n); struct Si { u32 z[21]; Bp* m_84; u32 x[2]; void* m_96; u32 w[189]; int m_856; void rp(Ph* p); }; void Si::rp(Ph* p) { La<Pr> a(m_856); m_84->ro(&p->m_16.m_20, a); if (a.n) fn_01056c44(m_96, a.d, a.n); }
// as ._ZN2Si2rpEP2Ph 00e4223c