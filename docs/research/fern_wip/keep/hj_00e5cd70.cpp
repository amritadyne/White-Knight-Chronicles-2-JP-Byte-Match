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
struct Wd; struct En { u32 z[6]; Wd* m_24; }; struct Ci { u32 z[4]; u16 y; u8 m_18a; }; struct It { u32 z[4]; u16 y; u8 m_18; u8 y2; u32 x[2]; char* m_28; }; struct CI { u32 z[2]; En* m_8; u32 y[6]; u16 m_36; u32 x[2]; It* m_48; }; extern u32 lbl_0157c58c[]; struct E1 { Wd* w; CI* c; void* a; int b; float i, m; }; extern "C" void fn_00df02f8(E1& e); extern "C" void fn_00df08b0(E1& e); extern "C" void fn_00e3aaa8(Wd* w, E1& e); extern "C" void fn_00e3a8d0(Wd* w, E1& e); struct CD { u32 z[7]; u16 m_28; float m_32; void sb(u32 c_, char b, float f); };
void CD::sb(u32 c_, char b, float f) { CI* c = (CI*)c_; char& p = *(char*)(c->m_48->m_28 + m_28); if (b != (p != 0)) { p = b; if (!b) { c->m_48->m_18 |= 4; E1 e; e.w = c->m_8->m_24; e.c = c; e.a = lbl_0157c58c; e.b = b; if (c->m_36) fn_00df02f8(e); fn_00e3a8d0(e.w, e); } else { c->m_48->m_18 &= ~4; E1 e; e.w = c->m_8->m_24; e.c = c; e.a = lbl_0157c58c; e.b = false; e.i = f; e.m = m_32; if (c->m_36) fn_00df08b0(e); fn_00e3aaa8(e.w, e); } } }
// as ._ZN2CD2sbEjcf 00e5cd70
