#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct Cl { u32 z[4]; s8 m_16; }; struct Bd { u8 z[166]; u16 m_166; u8 y[348]; u16 m_516; }; struct Cp { u32 z[12]; }; struct Co { Cp* m_0; u32 z[7]; Cp m_32[256]; }; struct Rm; struct Ev { Bd* a; Bd* b; }; struct Rm; struct Ee { const Cl* a; const Cl* b; u32 z; Co* c; u32 p[64]; Rm* m; u32 zz[3]; Ee() {} Ee(const Cl& a_, const Cl& b_, Rm* m_, Co& c_) : a(&a_), b(&b_), c(&c_), m(m_) { for (int i = int(c_.m_0 - c_.m_32) - 1; i >= 0; i--) p[i] = 0; } }; struct Wd; extern "C" { void fn_00e3a130(Wd* w, Ee& e); void fn_00dfc858(Bd* b, Ee& e); } struct Rm : hkReferencedObject { u32 y; Wd* m_12; u32 x[2]; s16 m_24; void rm(const Cl& a, const Cl& b, Co& c); }; static inline Bd* gb(const Cl& c) { return (Bd*)((char*)&c + c.m_16); } static inline u16 mi(u16 a, u16 b) { return a < b ? a : b; } template <class T> static inline const T& mi2(const T& a, const T& b) { return a < b ? a : b; } void Rm::rm(const Cl& a, const Cl& b, Co& c) { if (--m_24 == -1) { Bd* p = gb(a); Bd* q = gb(b); m_24 = mi(p->m_166, q->m_166); Ee e; const Cl* const* q0 = 0; e.a = &a; e.b = &b; e.m = this; e.c = &c; int i = c.m_0 - c.m_32; while (--i >= 0) e.p[i] = 0; fn_00e3a130(m_12, e); if (p->m_516) fn_00dfc858(p, e); if (q->m_516) fn_00dfc858(q, e); } }
// as ._ZN2Rm2rmERK2ClS2_R2Co 00e51390