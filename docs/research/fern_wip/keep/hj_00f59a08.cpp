#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct Ph; struct Ol { virtual void l0(); }; struct Sh; extern "C" { void fn_01057274(const void* p); void fn_01057384(Ph* p, Ol* l); void fn_01057394(Ph* p, Ol* l); void fn_010571c4(void* a, int n, int s); } struct TT { void* al(int n, int c) __asm__("fn_01057264"); }; extern float g_0141e160[8]; struct Rj : hkReferencedObject, Ol { virtual void r0(); virtual void l0(); const u32* m_12; Rj() { } }; struct Wi { Ph* m_0; Sh* m_4; u32 z[22]; }; struct Ch { u32 z[4]; u32 m_16[1]; }; struct Wb : hkReferencedObject { hkBool m_8; u8 m_9; Wb() : m_8(false), m_9(0) {} }; struct Wc : Wb { u32 m_12; hkArray<Wi> m_16; Rj m_28; float m_44, m_48; Wc() { m_44 = g_0141e160[6]; m_9 = 2; m_48 = g_0141e160[6]; m_8 = false; } virtual void w1(); Wc* cl(const Ch& c, const hkArray<Ph*>& p); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)((TT*)TM)->al(n, 11); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {} }; Wc* Wc::cl(const Ch& c, const hkArray<Ph*>& p) { const hkArray<Wi>& o = m_16; Wc* w = new Wc; const int n = o.m_size; { hkArray<Wi>& a = w->m_16; const int q = a.m_capacityAndFlags & 0x3fffffff; if (n > q) { const int m = q * 2; fn_010571c4(&a, n < m ? m : n, 96); } a.m_size = n; } for (u8 i = 0; i < n; i++) { Wi& d = w->m_16[i]; const Wi& s = o[i]; d.m_4 = s.m_4; fn_01057274(d.m_4); Ph* h = p[i]; d.m_0 = h; fn_01057274(h); fn_01057384(h, &m_28); fn_01057394(h, &w->m_28); w->m_28.m_12 = c.m_16; } w->m_12 = m_12; w->m_44 = m_44; w->m_48 = m_48; return w; }
// as ._ZN2Wc2clERK2ChRK7hkArrayIP2PhE 00f59a08