import r3; from r3 import *
b1=dict(F['00b1d394'])['f00']; F.clear()
D0='bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32);'
for r_ in ('Rd*','void*'):
 for v_ in ('void*','u32*'):
  for sk in ('u32','u16'):
   for m in range(8):
    if m and (v_!='void*' or sk!='u32'): continue
    ps=['int*' if m>>i&1 else 'u16*' for i in range(3)]
    t=b1.replace(D0,'bool fn_00ae4d4c(%s, %s); void fn_00ae4e2c(%s, %s);'%(r_,', '.join(ps),r_,sk))
    a=['&k','&x','&b']; t=t.replace('(r, &k, &x, &b)','(r, %s)'%', '.join('(int*)'+q if m>>i&1 else q for i,q in enumerate(a)))
    t=t.replace('virtual void v16(void*, int);','virtual void v16(%s, int);'%v_)
    F.setdefault('00b1d394',[]).append((r_[0]+v_[0]+sk[1:]+str(m),t))
s=b1.replace('u32 v; r->lv','')
for i,(a,b) in enumerate((('u16 k, b, x; u32 v;','u32 v; u16 k, b, x;'),('u16 k, b, x; u32 v;','u16 k; u16 b; u16 x; union { u32 v; float fv; };'),('o->f16 = v;','o->f16 = *(int*)&v;'),('r->v16(&v, 4); o->f16 = v;','o->f16 = r->g4();'),)):
    t=b1.replace(a,b)
    if i==3: t=t.replace('r->v16(&v, 4); o->f20 = v;','o->f20 = r->g4();').replace('virtual void v16(void*, int);','virtual void v16(void*, int); u32 g4() { u32 v; v16(&v, 4); return v; }')
    F['00b1d394'].append(('z%d'%i,t))
if __name__=='__main__': main()
