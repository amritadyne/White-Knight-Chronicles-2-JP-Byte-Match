#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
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
template <class T> struct hkArray { T* m_data; volatile int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Et { u32 z[8]; u16 m_32; }; struct Is { u32 z[3]; int m_12, m_16; u32 y[18]; hkArray<Et*> m_92; }; struct Wd { u32 z[10]; hkArray<Et*> m_40; }; struct Tk { u32 z[6]; Wd* m_24; }; struct J2 { u32 z; int m_4; }; struct J3 { u32 z[3]; Tk* m_12; u32 y[2]; u16 m_24; }; enum Jr { J0, J1 }; struct Jo { u32 z[2]; u16 m_8; u16 a; u32 b; Is* m_16; u32 y; u16 m_24; Jr pp(const J2& q, J3& j); };
Jr Jo::pp(const J2& q, J3& j) { Is* s = m_16; if (s && s->m_92.m_size) { hkArray<Et*>& a = s->m_92; const int n = a.m_size; s->m_12 += n; s->m_16 += n; const int k8 = q.m_4; Tk* t = j.m_12; m_24 = n; m_8 = k8; hkArray<Et*>& d = t->m_24->m_40; for (int i = 0; i < n; i++) { Et* e = a[i]; e->m_32 = d.m_size; if (d.m_size == (d.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&d, 4); d.m_data[d.m_size++] = e; } if (a.m_capacityAndFlags >= 0) TM->deallocateChunk(a.m_data, a.m_capacityAndFlags * sizeof(Et*), 24); a.m_data = 0; a.m_size = 0; a.m_capacityAndFlags = (a.m_capacityAndFlags & 0x40000000) | 0x80000000; return J1; } else if (m_24 > 1) { m_24--; m_8++; j.m_24 = 1; return J1; } else return J0; }
// as ._ZN2Jo2ppERK2J2R2J3 00e2ace0