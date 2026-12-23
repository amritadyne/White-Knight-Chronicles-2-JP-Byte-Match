import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from mk import *
C={}
D='struct E { u16 size, off; }; struct G { char p[20]; u16 at; }; extern G g; struct A { %s }; extern "C" void fn_00b000f8(A* s, u8 v) { %s }'
F1='union { u8 raw[136]; struct { char p[28]; E e[21]; u16 cur; u16 z; char q[16]; u32 n; }; }; %s'
M=[]
for off,use in (('u16 off','off'),('const u16& off','off'),('int off','off'),('G* t','t->at'),('int z','g.at')):
    for sz in ('u16 size','int size'):
      for b in ('e[k].off = O; e[k].size = size;','e[k].size = size; e[k].off = O;','u16 o = O; e[k].size = size; e[k].off = o;','E x; x.size = size; x.off = O; e[k] = x;','u32 o = O; e[k].size = size; e[k].off = o;','E& x = e[k]; u16 o = O; x.size = size; x.off = o;'):
       for inc in ('u32 k = n; n = k + 1; B c = k;','u32 k = n; B n = k + 1; c = k;','u32 k = n++; B c = k;'):
        M.append(({'t->at':'&g','g.at':'0'}.get(use,'g.at'),f'u16 slot(u16& c, {sz}, {off}) {{ u16 i = c; if (i <= 15) return i; {inc.replace("B",b.replace("O",use))} return k; }} u8* at(u32 i) {{ return raw + e[i].off; }}'))
C['00b000f8']=[D%(F1%m,f'*s->at(s->slot(s->cur, 10, {g})) = v;') for g,m in M]
go('w5','',C)
