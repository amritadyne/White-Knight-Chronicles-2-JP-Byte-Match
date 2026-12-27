struct B { char* rel(int o) { return (char*)this + o; } }; struct T { int x[4];  u32 a16; int y[5];  int n;  u32 a44; };
u32 f(T* t, int k) { int** e = (int**)(((B*)t)->rel(t->a44) + t->a16); for (u32 i = 0; i < t->n; i++) if (*e[i] == k) return i; return 0; }
