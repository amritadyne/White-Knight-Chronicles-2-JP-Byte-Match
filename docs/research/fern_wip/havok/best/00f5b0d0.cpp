#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct hkV { V4 q; }; struct Wi { hkV z[5]; hkV m_80; hkV m_96; hkV y[7]; }; struct Dt { u32 z[8]; s8 m_32; }; struct Vi { u32 z[7]; Dt* m_28; u32 y[10]; Wi* m_72; }; struct B0 { u32 z[4]; }; struct B1 { u32 z[4]; u32 q; }; struct In : B0, B1 { u32 m_32() const { return q; } }; struct Rz { u32 z[20]; }; struct Ou { hkV m_0, m_16; void* m_32; B1* m_36; u32 z[2]; u32 m_48; u32 m_52; void* m_56; int m_60; Rz* m_64; int m_68; int m_72; u8 m_76; }; struct Ph { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void up(); u32 z[47]; void* m_192; int m_196; }; struct Rc { u32 z[3]; void* m_12; Ph* m_16; int gw(const Vi& v, In* x, u32 g, Ou* o, Rz* r); };
int Rc::gw(const Vi& v, In* x, u32 g, Ou* o, Rz* r) { s8 n = 0; m_16->up(); const int k = m_16->m_196; if (k > 0) { n = v.m_28->m_32; u8 i = -1; while (++i < n) { const Wi& w = v.m_72[i]; o->m_0 = w.m_80; o->m_16 = w.m_96; o->m_32 = m_12; o->m_36 = x; o->m_48 = x->m_32(); o->m_52 = g; o->m_76 = 0; o->m_56 = m_16->m_192; o->m_60 = k; o->m_64 = r; o->m_68 = 1; o->m_72 = 0; o++; r++; } } return n; }
// as ._ZN2Rc2gwERK2ViP2InjP2OuP2Rz 00f5b0d0