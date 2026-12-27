extern "C" int fn_01058cc8(void*, void*);
struct T { int x[4];  int a16; int y[7];  int a48; int a52; int a56; u32 a60; u8 z; T* self;  u32 a72; char* rel(int o) { return (char*)this + o; } }; struct D {  u32 a;  u32 b;  u32 c;  int d; };
void f(T* t, D* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = (u32)(t->rel(b) + t->a56); d->d = t->a60; }
