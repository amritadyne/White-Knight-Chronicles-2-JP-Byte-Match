import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from mk import *
C={}
D='struct E { u16 size, off; }; struct A { %s }; struct G { char p[20]; u16 at; }; extern G g; extern "C" void fn_00b000f8(A* s, u8 v) { %s }'
F1='union { u8 raw[136]; struct { char p[28]; E e[21]; u16 cur; u16 z; char q[16]; u32 n; }; }; %s'
B=['if (i > 15) { u32 k = n; n = k + 1; e[k].size = size; e[k].off = off; c = k; r = (u16)k; }','if (i > 15) { u32 k = n; n = k + 1; E* x = &e[k]; x->size = size; x->off = off; c = k; r = (u16)k; }','if (i > 15) { u32 k = n; n = k + 1; E* x = &e[k]; u16 o = off; x->size = size; x->off = o; c = k; r = (u16)k; }']
M=[]
for rt in ('u32','u16'):
  for off in ('u16 off','const u16& off'):
    for b in B:
      M.append(f'{rt} slot(u16& c, int size, {off}) {{ {rt} i = c; {rt} r = i; {b} return r; }}')
U=['s->raw[s->e[s->slot(s->cur, 10, g.at)].off] = v;','u32 i = s->slot(s->cur, 10, g.at); s->raw[s->e[i].off] = v;']
C['00b000f8']=[D%(F1%m,u) for m in M for u in U]
C['00b000f8']+=[D%(F1%(m+' u8* at(u32 i) { return raw + e[i].off; }'),'*s->at(s->slot(s->cur, 10, g.at)) = v;') for m in M]
go('w3','',C)
