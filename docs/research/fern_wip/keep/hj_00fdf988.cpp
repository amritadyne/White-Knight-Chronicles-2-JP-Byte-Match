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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; const int p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = 12 + p; } } static inline void tl(const char* n, const char* m) { MSt* s = tms; u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(1 + e); } } struct hkVx { V4 q; }; struct Qe { u32 z[8]; int* m_32; u32 y[3]; }; struct Qu { hkVx m_0, m_16, m_32; void* m_48; u32 z; Qe* m_56; int m_60; }; struct M3 { const void* m_32; int m_36; int m_40; void st(const void* p) { m_32 = p; m_40 = m_36 = 512; } }; struct Mi { hkVx a; hkVx b; M3 c; }; struct M2 { void dc(void* p, int n, int c) __asm__("fn_01057194"); }; extern __thread M2* tls_m2 __asm__("hkThreadMemory__s_threadMemoryInstance"); template <class T> struct Hk { T* d; int n; int cap; ~Hk() { if (cap >= 0) tls_m2->dc(d, cap * sizeof(T), 24); } }; static inline void it(Mi* p, const Qu& r) { p->b = r.m_32; p->c.st(r.m_48); } struct Vm { u32 z[24]; }; extern "C" { void fn_010577d4(Vm*, const Mi*, const Qe*, Hk<int>*); void fn_010572f4(void*, int); int fn_010577c4(void*, Qu*, Qu*, int); } struct Ia : Hk<int> { Ia(int* b, int c) { d = b; n = 0; cap = c | 0x80000000; } void pb(int x) { if (n == (cap & 0x3fffffff)) fn_010572f4(this, 4); d[n++] = x; } };
int f(void* t, u64 q_) { Qu* q = (Qu*)(u32)q_; __typeof__(q->m_48) b593 = q->m_48; tm("TtCollQueryMoppAabbQuery"); { Mi m; Mi& pm = m; pm.b = q->m_32; pm.c.st(b593); for (int i = 0; i < q->m_60; i++) { Qe& e = q->m_56[i]; Ia a(e.m_32, 1024); Vm v; fn_010577d4(&v, &m, &e, &a); a.pb(-1); } } tm("Et"); return fn_010577c4(t, q, q, 0); }
// as ._Z1fPvy 00fdf988
