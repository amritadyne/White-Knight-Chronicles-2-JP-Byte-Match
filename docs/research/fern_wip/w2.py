import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from mk import *
C={}
D='struct E { u16 size, off; }; struct A { char p[28]; E e[21]; u16 cur; u16 z; char q[16]; u32 n; %s }; struct G { char p[20]; u16 at; }; extern G g; extern "C" void fn_00b000f8(A* s, u8 v) { %s }'
M=['u16 slot(u16& c, int size, u16 off) { u16 i = c; if (i > 15) { u32 k = n++; e[k].size = size; e[k].off = off; c = k; i = k; } return i; }',
'u16 slot(u16& c, int size, const u16& off) { u16 i = c; if (i > 15) { u32 k = n++; e[k].size = size; e[k].off = off; c = k; i = k; } return i; }',
'u32 slot(u16& c, int size, const u16& off) { u32 i = c; if (i > 15) { u32 k = n++; e[k].size = size; e[k].off = off; c = k; i = (u16)k; } return i; }',
'u32 slot(u16* c, int size, const u16& off) { u32 i = *c; if (i > 15) { u32 k = n; n = k + 1; E* x = &e[k]; x->size = size; x->off = off; *c = k; i = (u16)k; } return i; }',
'u16 slot(u16* c, int size, const u16& off) { u16 i = *c; if (i > 15) { u32 k = n; n = k + 1; e[k].size = size; e[k].off = off; *c = i = k; } return i; }',
'u16 slot(u16* c, int size, const u16& off) { if (*c > 15) { u32 k = n; n = k + 1; e[k].size = size; e[k].off = off; *c = k; } return *c; }']
C['00b000f8']=[D%(m,'*((u8*)s + s->e[s->slot(%ss->cur, 10, g.at)].off) = v;'%('&' if 'u16* c' in m else '')) for m in M]+[D%(m,'u16 i = s->slot(%ss->cur, 10, g.at); u8* b = (u8*)s; b[s->e[i].off] = v;'%('&' if 'u16* c' in m else '')) for m in M]
go('w2','',C)
