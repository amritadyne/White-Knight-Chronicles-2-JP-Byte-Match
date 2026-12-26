import nz8; from nz8 import *
s7=F['00adf7ac'][0][1]; s7=F['00adf7ac'][-1][1] if 0 else s7
import nz7 as _n
F.clear()
b7=G['00adf7ac'][0]
for t in ('int','long','u32','s64'):
  for c in ('(u32)pq.st[p]','(size_t)pq.st[p]','(void*)pq.st[p]','(u64)(u32)pq.st[p]','(u32)(int)pq.st[p]'):
    q=b7.replace('u32 st[5]; }; extern','%s st[5]; }; extern'%t).replace('pq.st[p]',c)
    if t=='s64': q=b7.replace('pq.st[p]',c).replace('int r = fn_0105af68(&t->id','int ss = pq.st[p]; int r = fn_0105af68(&t->id').replace(c+', 1',c.replace('pq.st[p]','ss')+', 1')
    if c.startswith('(void'): q=q.replace('int, u64, u64, const','int, void*, u64, const')
    F.setdefault('00adf7ac',[]).append(('',q))
    q2=q.replace('u32 p = t->pr; if (unlikely(p > 4)) p = 3; ','u32 p = t->pr; if (unlikely(p > 4)) p = 3; const u32 zz = 0; ')
# d8
for r_ in ('int','u32'):
  C('00ada0d8','vjjb',z+'%s f() { return 0; }'%r_); F['00ada0d8'].pop()
  for b in ('return b ? 0x80010713 : 0x80010702;','if (b) return 0x80010713; return 0x80010702;','return !b ? 0x80010702 : 0x80010713;'):
    C('00ada0d8','jjb',z+'%s f(u32 a, u32 c, bool b) { %s }'%(r_,b))
# 1dc
for sw in ('int m = 0; if ((x & 3) == 2) m = 1; else if ((x & 3) == 3) m = 2; ','int m; if ((x & 3) == 2) m = 1; else if ((x & 3) == 3) m = 2; else m = 0; ','int m = (x & 3) == 2 ? 1 : (x & 3) == 3 ? 2 : 0; ','int m; switch (x & 3) { case 2: m = 1; break; case 3: m = 2; break; default: m = 0; } '):
  A='((x & 4) ? 1024 : 0)'
  for e in ('return m | ((x & 8) ? 64 : 0) | ((x & 16) ? 512 : 0) | ((x & 4) ? 1024 : (x & 2048) ? 4096 : 0);','int c = (x & 8) ? 64 : 0, t = (x & 16) ? 512 : 0, a = (x & 4) ? 1024 : (x & 2048) ? 4096 : 0; return m | c | t | a;','if (x & 8) m |= 64; if (x & 16) m |= 512; if (x & 4) m |= 1024; else if (x & 2048) m |= 4096; return m;','return ((x & 4) ? 1024 : (x & 2048) ? 4096 : 0) | ((x & 16) ? 512 : 0) | ((x & 8) ? 64 : 0) | m;'):
    C('00ada1dc','j',z+'int f(u32 x) { %s%s }'%(sw,e)); 
# 5e0
for ty in ('int','bool'):
 for l in range(2):
  C('00ada5e0','P1T',z+'extern "C" { int fn_010589a8(const char*, void*); void fn_00ad88bc(void*, const char*, ...); }\nstruct SG { u32 z[6]; u32 fl; }; extern SG sg __asm__("lbl_SG");\nstruct T { u8 z[746]; char p[4]; };\n%s f(T* t) { if (unlikely(sg.fl & 16)) fn_00ad88bc(0, %s, t->p); u64 st[8]; %s }'%(ty,cs(0x1208ab0) if 0 else 'LG',['return fn_010589a8(t->p, st) == 0;','int r = fn_010589a8(t->p, st); return r == 0;'][l]))
# adfa50
for ty in ('int','bool'):
 for tt in ('s64','u64'):
  for c0 in ('if (likely(t > 0)) { ','if (likely(t >= 0)) { '):
   for b in ('T1 g = (u64)t / 1000000000; const Tm* p = fn_00bcdcc0(&g); ',):
    for z1 in ('fn_00bc80a0(o, 0, 36)','*o = Tm()','Tm q = { 0 }; *o = q'):
     for w in range(3):
      bb=['bool ok = false; %s%sok = p != 0; if (likely(ok)) *o = *p; else { %s; } } else { %s; } return ok;'%(c0,b,z1,z1),'%s%sif (likely(p != 0)) { *o = *p; return true; } } %s; return false;'%(c0,b,z1),'const Tm* p = 0; T1 g; %sg = (u64)t / 1000000000; p = fn_00bcdcc0(&g); } if (likely(p != 0)) *o = *p; else { %s; } return p != 0;'%(c0,z1)][w]
      C('00adfa50','xP2Tm',z+'typedef %s T1; struct Tm { int a[9]; };\nextern "C" { Tm* fn_00bcdcc0(const T1*); void* fn_00bc80a0(void*, int, u64); }\n%s f(s64 t, Tm* o) { %s }'%(tt,ty,bb))
# 582c 542c at u2 flags
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print([(x[0],x[2][-7:-4]) for x in r][:4])
