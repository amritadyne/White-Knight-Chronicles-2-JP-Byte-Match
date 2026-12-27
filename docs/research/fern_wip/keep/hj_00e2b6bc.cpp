#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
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
struct En { u32 z[50]; void* m_200; u32 y[7]; u8 m_232; }; struct Cl { u32 z[4]; signed char m_16; En* ow() const { return (En*)((char*)this + m_16); } }; struct Hd { u32 z; u8 y; signed char m_5; Cl* cl() const { return (Cl*)((char*)this + m_5); } }; struct Pr { Hd* a; Hd* b; }; struct Pa { Pr* d; int n; int c; void pb(const Pr& p) { if (n == (c & 0x3fffffff)) fn_00c86620(this, 8); d[n++] = p; } }; struct Wo { u8 z[104]; u8 m_104; u8 y[71]; Pa m_176; }; extern "C" struct Ag* fn_00e80fb4(Cl& a, Cl& b); extern "C" void fn_00e37408(Ag& a); struct EL { u32 v; Wo* m_4; void ad(Pr& p); };
void EL::ad(Pr& p) { Wo* w = m_4; Cl* a = p.a->cl(); Cl* b = p.b->cl(); En* x = a->ow(); En* y = b->ow(); if (__builtin_expect(w->m_104 && x->m_232 != 5 && y->m_232 != 5 && x->m_200 != y->m_200, 0)) w->m_176.pb(p); else { Ag* g = fn_00e80fb4(*a, *b); if (g) fn_00e37408(*g); } }
// as ._ZN2EL2adER2Pr 00e2b6bc