exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x47d2ac); T={'0':s}
o='Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub* r = &q->list[M->k++];'
assert o in s
T['1']=s.replace(o,'if (!M->recs[M->cur - 1].list) return 0; Sub* r = &M->recs[M->cur - 1].list[M->k++];')
T['2']=s.replace(o,'Sub* l = M->recs[M->cur - 1].list; if (!l) return 0; Sub* r = &l[M->k++];')
T['3']=s.replace(o,'Sub* l = M->recs[M->cur - 1].list; if (!l) return 0; Sub* r = l + M->k; M->k++;')
T['4']=s.replace(o,'Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub* r = q->list + M->k; M->k++;')
T['5']=s.replace(o,'Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub& R_ = q->list[M->k++]; Sub* r = &R_;')
T['6']=s.replace(o,'char* s; int x; '+o).replace('char* s = fn','s = fn').replace('int x = fn','x = fn')
T['7']=s.replace(o,'char* s; char* t; int x, y; '+o).replace('char* s = fn','s = fn').replace('int x = fn','x = fn').replace('char* t = fn','t = fn').replace('int y = fn','y = fn')
for ty in ('u32','char*','float*'):
  T['x'+ty]=s.replace('int x = fn',f'{ty} x = ({ty})fn').replace('r->c.i = x','r->c.i = (int)x')
fam.sv(0x47d2ac,T,4)
