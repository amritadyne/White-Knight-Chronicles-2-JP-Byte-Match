// Statement order follows momusdigital/fnv_decomp (CC0), hkpFastMeshShape.
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct Bu; struct SR : hkReferencedObject { u32 m_8; int m_12; SR(int t) { m_8 = 0; m_12 = t; } virtual void a0(); }; struct SP : SR { SP(int t) : SR(t) {} virtual void a5(); }; struct CX_ : SP { float m_16; CX_(int t, float r) : SP(t), m_16(r) {} virtual void a1(); }; struct TS : CX_ { u16 m_20; u8 m_22; u8 m_23; hkV m_32, m_48, m_64; hkV m_80; hkV& gv(int i) { return (&m_32)[i]; } hkV* gp() { return &m_32; }  TS(float r, u16 w, u8 k) : CX_(3, r) { m_20 = w; m_22 = k; m_23 = 0; m_80.q = z4(); } virtual void a2(); static void* operator new(__SIZE_TYPE__, void* p) { return p; } }; static inline void m4(hkV& o, const V4& a, const hkV& b) { o.q = vec_madd(a, b.q, z4()); } struct Pa { const char* m_0; int m_4; int m_8; const char* m_12; int m_16; int m_20; u32 m_24; int z[6]; int m_52; }; struct Ma { const u16* d; int n; int c; int sz() const { return n; } const u16& operator[](int i) const { return d[i]; } }; struct Fm { u32 z[8]; hkV m_32; u32 y; const Pa* m_52; u32 x[2]; Ma m_64; struct We { u8 v; u8 get() const { return v; } operator u8() const { return v; } } m_76; float m_80; const SR* gc(u32 k, Bu* b) const; };
const SR* Fm::gc(u32 k, Bu* b) const { const Pa& p = *m_52; const u16* ix = (const u16*)(p.m_12 + p.m_20 * k); const int f = p.m_24 & k; const int st = p.m_4; const char* ba = p.m_0; const V4* va = (const V4*)(ba + st * ix[0]); const V4* vb = (const V4*)(ba + st * ix[1 + f]); const V4* vc = (const V4*)(ba + st * ix[1 + (f ^ 1)]);  u16 w = 0; if (m_64.sz()) w = m_64[p.m_52 + k]; TS* t = new (b) TS(m_80, w, m_76.get()); m4(t->gv(0), *va, m_32); m4(t->gv(1), *vb, m_32); m4(t->gv(2), *vc, m_32); return t; }
// as ._ZNK2Fm2gcEjP2Bu 00ddc874
