#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct Li { virtual void l0(); }; struct Sm { Li** d; u16 n; u16 c; Sm() : d(0), n(0), c(0x8000) {} int ix(Li* t) const { for (int i = 0; i < n; i++) if (d[i] == t) return i; return -1; } }; struct Fe { Fe* m_n; }; struct Fl { Fe* h; int n; }; struct TT { u32 z[12]; Fl m_48; void* sl(int k, int c) __asm__("fn_00c8e418"); void* al(int c) { Fl& l = m_48; Fe* p = l.h; if (p) { l.n--; l.h = p->m_n; return p; } return sl(1, c); } }; struct Ex { Sm a, b; void* operator new(__SIZE_TYPE__ n) { return ((TT*)TM)->al(4); } }; struct En { u32 z[55]; Ex* m_220; void al(Li* l) __asm__("fn_00df3c54"); void ad(Li* l) { if (!m_220) m_220 = new Ex; if (m_220->b.ix(l) < 0) al(l); } }; struct Fb : hkReferencedObject { u32 z[10]; }; struct Fi : Fb, Li { hkArray<En*> m_52; hkBool ae(En* e); }; static inline int ix(const hkArray<En*>& a, En* t) { for (int i = 0; i < a.m_size; i++) if (a[i] == t) return i; return -1; }
hkBool Fi::ae(En* e) { if (!e || ix(m_52, e) >= 0) return false; hkArray<En*>& a = m_52; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = e; e->ad(this); return true; }
// as ._ZN2Fi2aeEP2En 00f2b2a0