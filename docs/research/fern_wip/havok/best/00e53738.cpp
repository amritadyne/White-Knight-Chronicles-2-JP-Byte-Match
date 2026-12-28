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
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Wd; struct Bd { u32 z[2]; Wd* m_8; u32 w; u32 m_16[37]; u8 y[68]; u8 m_232; u8 x[283]; u16 m_516; bool fx() const { if (m_232 == 5) return true; return m_232 == 4; } }; struct Ev { hkBaseObject* v; float m_4; u32 z; Bd* m_12; Bd* m_16; u32 y[3]; u32 m_32[8]; u32 m_64; }; struct In { const void* a; const void* b; u32 z; const void* m_12; const void* m_16; float m_20; float m_24; int m_28; const void* m_32; }; extern "C" { void fn_00e3a500(Wd* w, In& i); void fn_00dfcc38(Bd* b, In& i); void fn_00ee0260(Wd* w, Ev& e, float f, void* p); } static inline bool bf(const Bd* a, const Bd* b) { return a->fx() && b->fx(); } static inline bool bg(const Bd& a, const Bd& b) { if (a.fx() && b.fx()) return true; return false; } struct Cg { u32 z[5]; u32 m_20; void pr(Ev& e, float f, void* p); }; void Cg::pr(Ev& e, float f, void* p) { Wd* w = e.m_12->m_8; In i; i.a = e.m_12->m_16; i.b = e.m_16->m_16; i.m_12 = e.m_32; i.m_16 = &e.m_64; i.m_20 = f; i.m_24 = e.m_4; i.m_28 = 0; i.m_32 = &m_20; fn_00e3a500(w, i); if (e.m_12->m_516) fn_00dfcc38(e.m_12, i); if (e.m_16->m_516) fn_00dfcc38(e.m_16, i); const float g = i.m_20; Bd* a = e.m_12; Bd* b = e.m_16; if (!(a->fx() && b->fx())) fn_00ee0260(w, e, g, p); }
// as ._ZN2Cg2prER2EvfPv 00e53738