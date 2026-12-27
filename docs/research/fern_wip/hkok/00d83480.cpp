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
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
extern const V4 g_01216560, g_0120e530[16];
struct hkV { V4 q; void sa(float e) { union { V4 q; float r[4]; } t; t.r[0] = e; q = vec_splat(t.q, 0); } int eq3(const hkV& b, float e) const { V4 d = vec_sub(q, b.q); union { V4 q; float r[4]; } t; t.r[0] = e; V4 nz = {-0.0f,-0.0f,-0.0f,-0.0f}; V4 a = vec_andc(d, nz); V4 sp = vec_splat(t.q, 0); vector bool int k = (vector bool int)g_0120e530[14]; vector bool int m = vec_cmpge(sp, a); m = vec_or(k, m); return vec_all_eq((vector unsigned int)m, (vector unsigned int)vec_splat_s32(-1)); } };
extern hkV g_01557280; struct Ro { V4 m[3]; hkBool aeq(const Ro& o, float e) const __asm__("fn_00cc09dc"); }; extern Ro g_015571c0; struct Tr { Ro r; hkV t; };
struct Qu { V4 q; void set(const Ro& r) __asm__("fn_00c8ac04"); Qu() {} Qu(const Ro& r) { set(r); } }; struct QT { Qu r; hkV t; };
struct Sb { u8 m_t, m_st; u16 m_2; const void* m_4; u16 m_8, m_10; const void* m_12; u32 m_16; Sb(int t): m_t(t), m_st(1) { m_t = t; m_8 = 0; m_st = 1; m_2 = 0; m_12 = 0; m_4 = 0; m_10 = 1; m_16 = 0; } };
static inline void c4(void* d, const void* s, int n) { n = (u32)n >> 2; u32* a = (u32*)d; const u32* b = (const u32*)s; for (int i = 0; i < n; ++i) a[i] = b[i]; }
struct SQ : Sb { const hkReferencedObject** m_20; int m_24; hkBool m_28, m_29, m_30; QT m_32; SQ(const hkReferencedObject* const* s, int n, const Tr& t); };
SQ::SQ(const hkReferencedObject* const* s, int n, const Tr& t) : Sb(1) { m_32.r.set(t.r); m_32.t = t.t; void* p = TM->allocateChunk(n * 4, 40); m_20 = (const hkReferencedObject**)p; m_30 = true; m_24 = n; c4(m_20, s, m_24 * 4); for (int i = 0; i < n; i++) m_20[i]->addReference(); m_28 = !hkBool(m_32.t.eq3(g_01557280, 0.001f)); m_29 = !t.r.aeq(g_015571c0, 0.001f); }
// as ._ZN2SQC1EPKPK18hkReferencedObjectiRK2Tr 00d83480
// as ._ZN2SQC2EPKPK18hkReferencedObjectiRK2Tr 00d83668
