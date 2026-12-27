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
struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM*)TM)
extern "C" void fn_00c8f930(MM* m, void* p, int n, int k); struct Is; struct En; struct Pa { void** p; u16 n; u16 c; }; struct Is { u8 z[32]; u16 m_32; u8 y[2]; u32 a : 8, m_36 : 2, b : 22; void ad(struct Ac* a) __asm__("fn_00e7034c"); void rm(struct Ac* a) __asm__("fn_00e70550"); }; template<class T> struct Ab { T* d; int n; int c; ~Ab() { if (c >= 0) fn_00c8f930(MT, d, (c & 0x3fffffff) * sizeof(T), 24); } }; template<class T, int N> struct Ia : Ab<T> { T s[N]; Ia() { this->d = s; this->n = 0; this->c = 0x80000000 | N; } }; typedef Ab<En*> EA; struct Ac { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void ge(EA& a); u32 z[2]; Is* m_12; }; struct En { u32 z[50]; Is* m_200; u32 y[79]; Pa m_520; }; static inline int ix(Pa& a, void* v) { for (int i = 0; i < a.n; i++) if (a.p[i] == v) return i; return -1; }
void f(void* w, Ac* a, En* e) { { Pa& q = e->m_520; const int i = ix(q, a); q.n--; q.p[i] = q.p[q.n]; } e->m_200->m_36 = 1; Ia<En*, 4> l; a->ge(l); Is* s = 0; for (int i = 0; i < l.n; i++) { En* x = l.d[i]; if (x == e) continue; s = x->m_200; if (s->m_32 != 0xffff) break; } if (s != a->m_12) { a->m_12->rm(a); s->ad(a); } }
// as ._Z1fPvP2AcP2En 00e07700