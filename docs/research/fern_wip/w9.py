import w7; from w7 import *
z=open(os.environ['S']+'/b1b0e4_14.txt').read(); F.clear()
s4=SX['4']; assert s4 in z
W16='__builtin_altivec_stvx(%s%%s, 16, (void*)this);'%VI
X={'a':'void set(const Vx& x, const Vx& y) { %s a = x; }'%(W16%'y.q'),
'b':'void set(const Vx& x, const Vx& y) { Qd p = x.q, q = y.q; %s a.q = p; }'%(W16%'q'),
'c':'void set(const Vx& x, const Vx& y) { Qd q = y.q; Qd p = x.q; %s a.q = p; }'%(W16%'q'),
'd':'void set(const Vx& x, const Vx& y) { Qd q = y.q; Qd p = x.q; a.q = p; %s }'%(W16%'q'),
'e':'void set(Vx x, Vx y) { a = x; %s }'%(W16%'y.q'),'f':'void set(Vx x, Vx y) { %s a = x; }'%(W16%'y.q')}
E0='o->b.asg(m->d->v[i]->nm);'; assert E0 in z
for k,v in X.items():
  t=z.replace(s4,v); A_('00b1b0e4',k,t)
  A_('00b1b0e4',k+'v',t.replace('case 2: if','case 2: { Vx p; if') if 0 else t.replace(TC['a'],'Vx q(v[3], v[4], v[5]); Vx p(v[0], v[1], v[2]); o->bd.set(p, q);'))
  A_('00b1b0e4',k+'w',t.replace(TC['a'],TC['b']))
  A_('00b1b0e4',k+'n',t.replace('fn_00b0bad0(m, o);','m->ad(o);').replace('struct Mz { char x[28]; D2* d; };','struct Mz; extern "C" void fn_00b0bad0(Mz*, void*); struct Mz { char x[28]; D2* d; void ad(void* o) { fn_00b0bad0(this, o); } const char* nm(u32 i) { return d->v[i]->nm; } };').replace(E0,'o->b.asg(m->nm(i));'))
if __name__=='__main__': main()
