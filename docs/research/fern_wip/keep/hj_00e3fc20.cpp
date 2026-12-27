#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct RO : hkReferencedObject { void ar() const __asm__("fn_00c91ca4"); void rr() const __asm__("fn_00c922e8"); }; template <class T> struct Aq { T* d; u32 n; int c; Aq() {} ~Aq() { if (c >= 0) TM->deallocateChunk(d, c * sizeof(T), 24); } void rs(int k) __asm__("fn_00c86620"); void pb(const T& v) { if (n == (c & 0x3fffffff)) rs(sizeof(T)); d[n++] = v; } }; template <class T, int N> struct Iq : Aq<T> { T s[N]; Iq() { this->d = s; this->n = 0; this->c = 0x80000000 | N; } ~Iq() { } }; struct En; struct Ac : RO { virtual void a0(); virtual void ge(Aq<En*>& a); }; struct Is { u32 z[8]; u16 y; u16 m_34; u32 m_36 : 12, m_f : 2, m_g : 18; void ra(Ac* a) __asm__("fn_00e70550"); }; struct En { u32 z[50]; Is* m_200; u32 y[7]; u8 m_232; u8 w[287]; Ac** m_520; u16 m_524; }; struct AcI : Aq<Ac*> {}; struct Wo { u32 z[16]; Aq<Is*> m_64; void r(En* e, AcI& o); }; void Wo::r(En* e, AcI& o) { Is* s = e->m_200; Iq<En*, 16> a; for (int i = 0; i < e->m_524; i++) { Ac* c = e->m_520[i]; c->ge(a); bool ok = true; for (int j = 0; j < a.n; j++) { En* q = a.d[j]; if (q->m_232 != 5 && q != e) { ok = false; break; } } if (!ok) continue; o.pb(c); c->ar(); s->ra(c); s->m_f = 1; if (s->m_34 == 0xffff) { s->m_34 = (u16)m_64.n; m_64.pb(s); } nx: ; } }
// as ._ZN2Wo1rEP2EnR2AcI 00e3fc20