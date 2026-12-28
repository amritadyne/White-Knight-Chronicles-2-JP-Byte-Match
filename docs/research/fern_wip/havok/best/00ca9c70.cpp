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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM*)TM)
struct Bk { Bk* nx; }; static inline ND& alr(MM* m, int k, int c) { FL* q = &m->f[k]; ND* r = q->h; if (r) { q->n--; q->h = r->nx; } else r = (ND*)fn_00c8e418(m, k, c); return *r; } static inline MM* gi() { return MT; } static inline MM& gr() { return *MT; } static inline ND& al2(int k, int c) { return alr(MT, k, c); } static inline ND* al3(int k, int c) { return &alr(gi(), k, c); } struct Sp { u32 z[3]; }; struct Ci { Sp* m_0; int m_4, m_8, m_12; }; struct Se { Se(int a, int b) __asm__("fn_00cb6e4c"); u32 z; static void* operator new(unsigned int) { return &alr(MT, 1, 1); } }; struct Th { Th(int s) __asm__("fn_00cd8324"); u32 z; static void* operator new(unsigned int) { return &alr(MT, 4, 22); } }; struct JP : hkReferencedObject { virtual void a1(); }; struct SI { u32 a; }; struct SI; struct Rc { u32 z; void ar() __asm__("fn_00c91ca4"); int at(int n, SI* s, int p) __asm__("fn_00c97b60"); }; struct SP : JP { Rc* m_8; u32 m_12, m_16; hkBool m_20; int m_24; Se* m_28; u32 m_32; Th* m_36[6]; SP(const Ci& c); virtual void a1(); }; 
static inline void q8(Rc*& d, Sp* s) { d = (Rc*)s; } SP::SP(const Ci& c) : m_20(false), m_24(c.m_12) { m_28 = new Se(0, 1000); for (int i = 0; i < c.m_4; i++) m_36[i] = new Th(c.m_8); m_8 = (Rc*)c.m_0; m_8->ar(); const int n = c.m_4; m_12 = n; m_16 = n; SI x; m_8->at(m_12, &x, m_24); }
// as ._ZN2SPC2ERK2Ci 00ca9c70