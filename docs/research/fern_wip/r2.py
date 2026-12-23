import r1; from r1 import *
bb=dict(F['00b1c454'])['63']; F.clear()
P4=P3.replace(SE[3],SS[6]).replace(AS[0],AA[3])
assert P4!=P3
for x,n in (('00b1d034',8),('00b1d7fc',10),('00b1dfc4',3)):
    F[x]=[('0',bb.replace('00b1c454',x).replace('(t, r, 1)','(t, r, %d)'%n))]
R3=RD.replace('virtual int v16();','virtual void v16(void*, int);')
AT='''while (fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 1: { u32 v; r->v16(&v, 4); o->f16 = v; break; } case 2: { u32 v; r->v16(&v, 4); o->f20 = v; break; } default: fn_00ae4e2c(r, b); break; } }'''
AT2=AT.replace('u32 v; ','')
def g24(x,cal):
  H='struct stub_G { char x[8]; Bf b; u32 f16, f20; char y[36]; stub_G(); ~stub_G(); NW };\n'.replace('NW',NW)+nt('void',cal,'void*, Rd*, void*')+'extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); void fn_00b23834(void*); }\n'
  inn=lp('case 24: %s(t, r, o); break;'%cal)
  for i,(dl,at) in enumerate((('u16 k, b, x;',AT),('u16 k, b, x; u32 v;',AT2),('u32 v; u16 k, b, x;',AT2))):
    for j,ou in enumerate(('while (r->nx(0)) { if (r->kd() == 44) { BODY break; } }','while (r->nx(0)) { if (r->kd() != 44) continue; BODY break; }','bool ok = false; while (r->nx(0)) { if (r->kd() == 44) { ok = true; break; } } if (ok) { BODY }')):
      F.setdefault(x,[]).append(('%d%d'%(i,j),W+P4+R3+H+'stub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); %s r->lv(); fn_00b23834(o); return o; }\n// as ._Z1fPvP2Rd %s\n'%(ou.replace('BODY','o->b.asg(r->st()); %s %s %s'%(dl,at,inn)),x)))
g24('00b1d394','fn_00b1d034')
if __name__=='__main__': main()
