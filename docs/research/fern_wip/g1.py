import s4; from s4 import *
z=dict(F['00b1c7b4'])['0']; F.clear()
import r1
SS=r1.SS; AA=r1.AA
s0=[x for x in SS if x in z]; a0=[x for x in AA if x in z]
print(len(s0),len(a0)); print(z[z.index('struct Bf'):][:900]); print(z[-1500:])
F.clear()
def main(): pass
s0=max(s0,key=len) if s0 else None; a0=max(a0,key=len) if a0 else None
if s0 and a0:
  for i,s in enumerate(SS):
    for j,a in enumerate(AA): F.setdefault('00b1c7b4',[]).append(('s%d_%d'%(i,j),z.replace(s0,s).replace(a0,a)))
import itertools
A=F['00b1c7b4']; zz=z
def add(k,t): A.append((k,t))
add('i',z.replace('virtual void v16(void*, int)','virtual int v16(void*, int)'))
add('j',z.replace('virtual void en()','virtual int en()'))
add('k',z.replace('virtual void lv()','virtual int lv()'))
add('l',z.replace('virtual int kd()','virtual u32 kd()'))
add('m',z.replace('r->v16(&v, 4); o->f16 = v;','u32 v; r->v16(&v, 4); o->f16 = v;').replace('r->v16(&v, 4); o->f20 = v;','u32 v; r->v16(&v, 4); o->f20 = v;').replace('u32 v; for','for'))
add('n',z.replace('goto dn; } } } dn: ;','} } }'))
add('o',z.replace('fn_00b1c454(t, r, o);','fn_00b1c454(t, r, (char*)o);'))
add('p',z.replace('void fn_00b239f8(void*);','int fn_00b239f8(void*);'))
add('q',z.replace('{  o->b.asg(r->st());','{ const char* s = r->st(); o->b.asg(s);'))
add('r',z.replace('o->b.asg(r->st())','((Bf*)&o->b.n)->asg(r->st())'))
add('s',z.replace('o->b.asg(r->st())','((Bf*)((char*)o + 8))->asg(r->st())'))