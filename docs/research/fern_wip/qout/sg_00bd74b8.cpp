// Deleting destructor; the object comes from the small-block heap.
#include "wkc2.h"
extern "C" void fn_000f3500(void* heap, void* p, u32 size);
struct Ob { virtual void k(); virtual ~Ob() { } };
struct Obj : Ob { int a; virtual ~Obj() { } void operator delete(void* p) { fn_000f3500(0, p, 8); } };
extern "C" void fn_00bd74b8(Obj* o) { o->Obj::~Obj(); Obj::operator delete(o); }
