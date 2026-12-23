import v6; from v6 import *
b=dict(F['00b15308'])['f000s4i']; r=dict(F['00b15308'])['f001s4i']; F.clear()
I='void f(void*,'
A_('00b15308','base',b)
fr='for (bool m = fn_00ae4d4c(r, &k, &x, &b); m; m = fn_00ae4d4c(r, &k, &x, &b))'; assert fr in b
wh='while (fn_00ae4d4c(r, &k, &x, &b))'
H='static inline void pb(Ar<Ki>& a, u32 k, bool v) { a.push(Ki(k, v)); }\nstatic inline void pi(Ar<Ki>& a, u32 k, int v) { a.push(Ki(k, v)); }\nstatic inline void pf(Ar<Kf>& a, u32 k, float v) { a.push(Kf(k, v)); }\n'
c=b.replace('o->a.push(Ki(k, x == 1))','pb(o->a, k, x == 1)').replace('o->a.push(Ki(k, v[0]))','pi(o->a, k, v[0])').replace('o->f.push(Kf(k, v[0]))','pf(o->f, k, v[0])').replace(I,H+I); assert 'pb(o' in c and 'pi(o' in c and 'pf(o' in c
A_('00b15308','c',c)
A_('00b15308','cw',c.replace(fr,wh)); A_('00b15308','bw',b.replace(fr,wh))
H2='struct Ps { Ar<Ki> a; Ar<Kf> f; void b(u32 k, bool v) { a.push(Ki(k, v)); } void i(u32 k, int v) { a.push(Ki(k, v)); } void g(u32 k, float v) { f.push(Kf(k, v)); } };\n'
d=b.replace('Ar<Ki> a; Ar<Kf> f; };\n','Ps p; };\n',1).replace('struct O {',H2+'struct O {').replace('o->a.push(Ki(k, x == 1))','o->p.b(k, x == 1)').replace('o->a.push(Ki(k, v[0]))','o->p.i(k, v[0])').replace('o->f.push(Kf(k, v[0]))','o->p.g(k, v[0])')
A_('00b15308','d',d); A_('00b15308','dw',d.replace(fr,wh))
for n,t in (('b',b),('c',c),('d',d)):
  A_('00b15308',n+'k',t.replace('x == 1','x == true').replace('u16 k,','u16 k,'))
  A_('00b15308',n+'V',t.replace('Ki(int a, int b)','Ki(int a, const int& b)').replace('Kf(int a, float b)','Kf(int a, const float& b)'))
  A_('00b15308',n+'o',t.replace('case 6: case 7: case 9: ','').replace('default:','case 6: case 7: case 9: %s break; default:'%re.search(r'case 6: case 7: case 9: (.*?;) break;',t)[1]).replace('switch (k) { '+re.search(r'case 6: case 7: case 9: (.*?;) break;',t)[1]+' break;','switch (k) {'))
if __name__=='__main__': main()
