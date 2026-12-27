#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM*)TM)
extern "C" void fn_00c8f930(MM* m, void* p, int n, int k); template<class T> struct At { T* d; int n; int c; void pv(T t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void ps(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); const int i = n; T* e = &d[i]; n = i + 1; *e = t; } void pr(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } T& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } T& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } }; template<class T> struct Al : At<T> { Al() { this->d = 0; this->n = 0; this->c = 0x80000000; } ~Al() { if (this->c >= 0) fn_00c8f930(MT, this->d, (this->c & 0x3fffffff) * sizeof(T), 24); } }; struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct En { u32 z[41]; u16 m_164; u8 y[66]; u8 m_232; u8 y1[7]; hkV m_240; u8 y2[48]; hkV m_304; }; struct Cd { u8 z[12]; u8 m_12; u8 z1[3]; signed char m_16; En* en() { return (En*)(m_16 + (char*)this); } }; struct Pr { Cd* a; Cd* b; }; struct TQ { u32 z[4]; u32 m_16; void cb(int q, float t, u8*& s, u32 o_); }; extern "C" void fn_00e86520(u32& m, At<Pr>& o); extern "C" void fn_01056b84(const hkV& a, float t, hkV& b); static inline hkBool lo(const Pr& p, int q) { return p.a->m_12 < q; }
void TQ::cb(int q, float t, u8*& s, u32 o_) { At<Cd*>& o = *(At<Cd*>*)o_; Al<Pr> l; fn_00e86520(m_16, l); const int k = q; for (int i = 0; i < l.n; i++) { Pr& p = l.d[i]; if (p.a->m_12 >= q) { En* e = p.b->en(); if (e->m_232 != 5) { u8& b = s[e->m_164]; if (b > 7) continue; if (b == 0) { b = 1; fn_01056b84(e->m_304, t, e->m_240); } } o.pr(p.a);; } } }
// as ._ZN2TQ2cbEifRPhj 00edf9c0
