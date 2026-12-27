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
struct Fe { Fe* m_n; }; struct Fl { Fe* m_0; int m_4; Fe* get() { Fe* p = m_0; if (p) { m_4--; m_0 = p->m_n; } return p; } }; struct Tm { u32 a; u32 z[3]; char* m_16; u32 y[2]; char* m_28; u32 x[2]; Fl m_40[17]; void* sl(int r, int c) __asm__("fn_00c8e418"); void* al(int r, int c) { Fl& l = m_40[r]; void* p = l.m_0; if (p) { l.m_4--; l.m_0 = ((Fe*)p)->m_n; } else p = sl(r, c); return p; } void f1(void* p) __asm__("fn_00c90708"); }; struct Mt; extern "C" { void fn_00c91ca4(Mt* m); void fn_00c97b60(Mt* m, int n, void* o, u32 k); } struct Sm { Sm(int a, int b) __asm__("fn_00cb6e4c"); void* operator new(__SIZE_TYPE__) { return ((Tm*)TM)->al(1, 1); } u32 z[8]; }; struct Sb { Sb(int n) __asm__("fn_00cd8324"); void* operator new(__SIZE_TYPE__) { return ((Tm*)TM)->al(4, 22); } u32 z[16]; }; struct Ci { Mt* m_0; int m_4; int m_8; int m_12; }; struct Jp : hkReferencedObject { virtual void j3(); }; struct Sp : Jp { Mt* m_8; int m_12; int m_16; hkBool m_20; int m_24; Sm* m_28; u32 m_32; Sb* m_36[6]; Sp(const Ci& c); virtual ~Sp(); virtual void j3(); }; Sp::Sp(const Ci& c) : m_20(false) { m_24 = c.m_12; m_28 = new Sm(0, 1000); for (int i = 0; i < c.m_4; i++) m_36[i] = new Sb(c.m_8); m_8 = c.m_0; fn_00c91ca4(m_8); const int n = c.m_4; m_12 = n; m_16 = n; int l[4]; fn_00c97b60(m_8, n, l, m_24); }
// as ._ZN2SpC1ERK2Ci 00caa088