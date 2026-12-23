import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from mk import *
C={}
D='struct E { u16 size, off; %s }; struct A { %s }; struct G { char p[20]; u16 at; }; extern G g; extern "C" void fn_00b000f8(A* s, u8 v) { %s }'
F1='union { u8 raw[136]; struct { char p[28]; E e[21]; u16 cur; u16 z; char q[16]; u32 n; }; }; %s'
M=[]
for rt in ('u16','u32'):
  for off in ('u16 off','const u16& off'):
    for i0 in ('u16 i = c; if (i <= 15) return i;','u32 i = c; if (i <= 15) return i;','if (c <= 15) return c;'):
      for b in ('e[k].size = size; e[k].off = off;','E* x = &e[k]; u16 o = off; x->size = size; x->off = o;','e[k].set(size, off);'):
        M.append(f'{rt} slot(u16& c, int size, {off}) {{ {i0} u32 k = n; n = k + 1; {b} c = k; return (u16)k; }} u8* at(u32 i) {{ return raw + e[i].off; }}')
C['00b000f8']=[D%('void set(int a, u16 b) { size = a; off = b; }',F1%m,'*s->at(s->slot(s->cur, 10, g.at)) = v;') for m in M]
go('w4','',C)
