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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Qp { u64 a, b; }; struct Ds { u8 z[6960]; Qp q[34]; u32 m_7504; }; struct In { Ds* m_0; u32 z[19]; Qp m_80; u32 y[28]; void* m_208; }; struct Pt { V4 a, b, c; }; struct Ou { Pt* m_0; u32 z[3]; void* m_16; u32 y[3]; Pt m_32[64]; V4 x[2]; float m_3136; u32 w[11]; int m_3184, m_3188; u32 v[10]; void* m_3232; u32 q; Ou(void* m) : m_0(m_32), m_16(m), m_3136(3.40282e+38f), m_3184(0), m_3188(0), m_3232(0) {} }; struct Cg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pc(void* a, void* b, In& i, Ou& o); }; struct Ag { u32 z[2]; Cg* m_8; s8 m_12; void* m_16; void* m_20; }; extern "C" void fn_00e842a8(Ag* a, In& i, Ou& o, Cg* m);
void f(void* t, Ag** a, int n, In& in, void* mg) { tm("TtNarrowPhaseTOI"); for (int i = 0; i < n; i++) { Ag* e = a[i]; Ou o(mg); in.m_208 = &in.m_0->m_7504; in.m_80 = in.m_0->q[e->m_12]; fn_00e842a8(e, in, o, e->m_8); if (o.m_0 != o.m_32) e->m_8->pc(e->m_16, e->m_20, in, o); } tm("Et"); }
// as ._Z1fPvPP2AgiR2InS_ 00edf3e0