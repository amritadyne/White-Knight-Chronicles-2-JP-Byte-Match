import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from mk import *
C={}
D='struct E { u16 size, off; }; struct A { char p[28]; E e[21]; %s cur; u16 z; char q[16]; u32 n; }; struct G { char p[20]; u16 at; }; extern G* g; extern "C" void fn_00b000f8(A* s, u8 v) { %s }'
C['00b000f8']=[D%x for x in (('u16','u16 i = s->cur; if (i > 15) { i = s->n++; s->e[i].size = 10; s->e[i].off = g->at; s->cur = i; } *((u8*)s + s->e[i].off) = v;'),('u16','u16 i = s->cur; if (i > 15) { u32 k = s->n++; s->e[k].size = 10; s->e[k].off = g->at; s->cur = k; i = k; } *((u8*)s + s->e[i].off) = v;'),('u16','u16 i = s->cur; if (i > 15) { u32 k = s->n; s->n = k + 1; E* e = &s->e[k]; e->size = 10; e->off = g->at; i = k; s->cur = k; } *((u8*)s + s->e[i].off) = v;'),('u16','if (s->cur > 15) { u32 k = s->n++; s->e[k].size = 10; s->e[k].off = g->at; s->cur = k; } *((u8*)s + s->e[s->cur].off) = v;'))]
go('w1','',C)
