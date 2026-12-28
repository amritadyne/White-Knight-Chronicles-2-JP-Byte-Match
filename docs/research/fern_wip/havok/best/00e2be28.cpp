#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct Cl { u8 z[16]; s8 m_16; u8 y[9]; s8 m_26; }; struct Bh { u32 a; u8 b; s8 m_5; Cl* gc() const { return (Cl*)((char*)this + m_5); } }; struct Bd { u8 z[200]; void* m_200; u8 y[28]; u8 m_232; }; struct Qp { u64 a, b; }; struct Ds { u8 z[6832]; s8 m_6832[12][10]; Qp q[1]; }; struct Di { Ds* m_0; u32 z[19]; Qp m_80; }; struct Wd { u8 z[116]; Di* m_116; }; struct Pp { Bh* a; Bh* b; }; extern "C" void fn_00e370d0(Cl* a, Cl* b, Di* d); struct Mw { u32 z[3]; Wd* m_12; u8 y[88]; hkBool m_104; }; struct Mx : Mw { struct Ax : hkArray<Pp> { void gr(int n) __asm__("._ZN11A0_00c866201rEi"); void pushBack(const Pp& p) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) gr(8); m_data[m_size++] = p; } }; Ax m_108; }; struct Bl { u32 m_0; Mx* m_4; void ad(Pp& p); }; static inline Bd* gb(Cl* c) { return (Bd*)((char*)c + c->m_16); } void Bl::ad(Pp& p) { Cl* a = p.a->gc(); Cl* b = p.b->gc(); Bd* x = gb(a); Bd* y = gb(b); if (m_4->m_104) { if (x->m_232 != 5 && y->m_232 != 5 && x->m_200 != y->m_200) { m_4->m_108.pushBack(p); return; } } Di* d = m_4->m_12->m_116; const int k = d->m_0->m_6832[a->m_26][b->m_26]; if (k) { const Qp& q = d->m_0->q[k]; d->m_80 = q; fn_00e370d0(a, b, d); } }
// as ._ZN2Bl2adER2Pp 00e2be28