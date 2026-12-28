#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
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
extern "C" void fn_00bc8580(void* d, const void* s, u32 n); struct Bl { u32 z[26]; }; struct En { Bl m_0; int m_104; char m_108; u8 m_109; u8 y[2]; }; static inline int ia(const hkArray<int>& a, int k) { for (int i = 0; i < a.getSize(); i++) if (a[i] == k) return i; return -1; } struct CL { u32 z[13]; hkArray<int> m_52; En* m_64; Bl m_68; hkBool m_172; u8 y[3]; hkBool m_176; u8 x[7]; hkBool m_184; int m_188; hkBool m_192; int ix(int k) const { for (int i = 0; i < m_52.m_size; i++) if (m_52.m_data[i] == k) return i; return -1; } void ad(int id); };
void CL::ad(int id) { if (ia(m_52, id) == -1) { bool s = false; bool w = true; if (m_184.m_bool) { s = id == m_188; w = s; } if (w) { En* e = m_64; e->m_109 = 1; e->m_104 = id; e->m_108 = m_172.m_bool; fn_00bc8580(e, &m_68, 104); m_64 = m_64 + 1; hkBool& h = m_176; h = h.m_bool || s; } m_52.pushBack(id); } if (m_176.m_bool) m_192 = true; }
// as ._ZN2CL2adEi 00ef2a00