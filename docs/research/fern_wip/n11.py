from nb import *
f,s=src('00b5dcb0'); s=s.replace('_00b5dcb0','$'); i=s.index('struct E$'); print(s[i:i+300])
A=s[i:s.index('// as')]
B='struct B$ { char* rel(int o) { return (char*)this + o; } }; struct T$ { int x[4]; int a16; int y[5]; u32 n; int a44; };\nu32 f$(T$* t, int k) { u32 n = t->n; int* e = (int*)(((B$*)t)->rel(t->a44) + t->a16); %s }\n'
N('00b63984','00b5dcb0',[[(A,B%x)] for x in ['for (u32 i = 0; i < n; ++i, ++e) if (*e == k) return i; return 0;','for (u32 i = 0; i < n; ++i) if (e[i] == k) return i; return 0;','u32 i; for (i = 0; i < n; ++i, ++e) if (*e == k) return i; i = 0; return i;']],show=900)
