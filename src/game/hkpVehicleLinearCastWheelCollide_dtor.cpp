// hkpVehicleLinearCastWheelCollide::~hkpVehicleLinearCastWheelCollide. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkFreeNode { hkFreeNode* next; }; struct hkFreeList { hkFreeNode* head; int n; void put(hkFreeNode* p) { n++; p->next = head; head = p; } };
struct hkThreadMemory; extern "C" void fn_00c8e590(hkThreadMemory*, int, void*, int); extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
struct hkThreadMemory { virtual void* allocate(int, int); virtual void deallocate(void*); char z[32]; int limit; hkFreeList lists[17]; void deallocateRow(void* p, int row, int cl) { if (lists[row].n < limit) { hkFreeList* l = &lists[row]; l->put((hkFreeNode*)p); } else fn_00c8e590(this, row, p, cl); } };
extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int); extern "C" void fn_00c922e8(const void*);
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; virtual ~hkReferencedObject() {} void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 11); } void removeReference() const { fn_00c922e8(this); } };

template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct hkpPhantomOverlapListener { virtual void a(); }; struct hkpPhantom : hkReferencedObject {}; extern "C" void fn_00e02ed4(hkpPhantom*, hkpPhantomOverlapListener*);
struct unk_00f470c8_a0 : hkReferencedObject, hkpPhantomOverlapListener { virtual ~unk_00f470c8_a0(); };
struct WheelState { hkpPhantom* phantom; const hkReferencedObject* shape; int z[22]; };
struct hkpVehicleWheelCollide : hkReferencedObject { int used, type; virtual ~hkpVehicleWheelCollide() {} };
struct hkpVehicleLinearCastWheelCollide : hkpVehicleWheelCollide { hkArray<WheelState> wheelStates; unk_00f470c8_a0 reject; virtual ~hkpVehicleLinearCastWheelCollide(); };
hkpVehicleLinearCastWheelCollide::~hkpVehicleLinearCastWheelCollide() { hkArray<WheelState>& a = wheelStates; int n = a.n; for (int i = 0; i < n; i++) { WheelState& w = a[i]; w.shape->removeReference(); hkpPhantom* p = w.phantom; if (size != 0 && p->size != 0) fn_00e02ed4(p, &reject); p->removeReference(); } }
