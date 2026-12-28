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
struct ND { ND* nx; }; struct FL { ND* h; int n; }; struct MM; extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[40]; FL f[17]; void* al(int k, int s) { FL* q = &f[k]; u32 p = (int)q->h; if (p) { return (void*)p; q->n--; q->h = ((ND*)p)->nx; } return fn_00c8e418(this, k, s); } }; struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct MS { u32 z[4]; u32* cur; u32 y[7]; u32* cap; }; extern __thread MS* hkMonitorStream__m_instance; static inline u32 tb() { u32 t; __asm__ volatile("mftb %0" : "=r"(t)); return t; } static inline void tm(const char* s) { MS* m = hkMonitorStream__m_instance; u32* c = m->cur; if (c < m->cap) { c[0] = (u32)s; c[1] = tb(); m->cur = c + 3; } } struct En { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void mk(); }; struct Md { u16 k; u16 p[7]; u16 sz; u16 p2[7]; hkV v; void* operator new(__SIZE_TYPE__ n) { return ((MM*)hkThreadMemory__s_threadMemoryInstance)->al(3, 44); } Md(const hkV& a) { v = a; k = 26; sz = 48; } }; struct Ci { u32 z[5]; En* m_20; }; extern "C" { Md* fn_00e3b2f0(Ci*, int); void fn_00e3c220(Ci*, En&, Md*); } struct CM { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual Ci* ci(); void sv(En* e, En& w, const hkV& v); }; void CM::sv(En* e, En& w, const hkV& v) { Ci* c = ci(); if (c) { w.mk(); tm("TtSetSurfVel"); hkV t = v; if (c->m_20 == e) t.sn(t); Md* m = fn_00e3b2f0(c, 26); if (m) m->v = t; else { m = new Md(t); fn_00e3c220(c, w, m); } tm("Et"); } }
// as ._ZN2CM2svEP2EnRS0_RK3hkV 00e5223c