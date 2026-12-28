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
struct hkV { V4 q; }; static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern "C" { void fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); } struct No { No* n; }; struct FL { No* h; int n; void put(void* p) { n++; ((No*)p)->n = h; h = (No*)p; } No* get() { No* p = h; if (p) { n--; h = p->n; } return p; } }; struct TM4 { u32 z[9]; int m_36; FL m_40[17]; void fr(int r, void* p, int c) { if (m_40[r].n < m_36) m_40[r].put(p); else fn_00c8e590(this, r, p, c); } void* al(int r, int c) { No* p = m_40[r].get(); if (!p) p = (No*)fn_00c8e418(this, r, c); return p; } }; struct At { u16 m_0; u16 z[7]; u16 m_16; u32 y[3]; hkV m_32, m_48; At() { m_0 = 24; m_16 = 64; } void* operator new(__SIZE_TYPE__ n) { return ((TM4*)TM)->al(4, 44); } }; struct Ci; At* fa(Ci*, int) __asm__("fn_00e3b2f0"); void ad(Ci*, u32, At*) __asm__("fn_00e3c220"); struct Ci { u32 z[2]; u32 m_8; void sb(const hkV& a, const hkV& b); }; void Ci::sb(const hkV& a, const hkV& b) { At* p = fa(this, 24); if (p) { p->m_32 = a; p->m_48 = b; } else { At* q = new At; q->m_32 = a; q->m_48 = b; ad(this, m_8, q); } }
// as ._ZN2Ci2sbERK3hkVS2_ 00de9dd8