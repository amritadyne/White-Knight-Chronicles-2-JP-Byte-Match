#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { virtual ~hkBaseObject() {} virtual void __first_virtual(); };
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
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct V3 { float x, y, z, w; };
struct Op { u8 type; void* ent; float v[3]; float w; Op(u8 t, void* e, const V3& a) : type(t), ent(e) { v[0] = a.x; v[1] = a.y; v[2] = a.z; } };
struct W { u32 z[36]; int crit; void queue(const Op& o) __asm__("fn_00e05dc8"); };
struct Mo : hkReferencedObject { virtual void v0(const V3&); virtual void v1(const V3&); virtual void v2(const V3&); virtual void v3(const V3&); virtual void v4(const V3&); virtual void v5(const V3&); virtual void v6(const V3&); virtual void v7(const V3&); virtual void v8(const V3&); virtual void v9(const V3&); virtual void v10(const V3&); virtual void v11(const V3&); virtual void v12(const V3&); virtual void v13(const V3&); virtual void v14(const V3&); virtual void v15(const V3&); virtual void v16(const V3&); virtual void v17(const V3&); virtual void v18(const V3&); virtual void v19(const V3&); };
struct RB : hkReferencedObject { W* w; u32 z[53]; Mo m; void act() __asm__("fn_00df2d68"); Mo* mo() { return &m; } void g(const V3& v); };
void RB::g(const V3& v) { if (w && w->crit) { { Op o(29, this, v); w->queue(o); } return; } act(); mo()->v19(v); }
// as ._ZN2RB1gERK2V3 00df6b2c