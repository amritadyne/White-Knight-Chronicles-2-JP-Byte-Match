import t4,itertools; from t4 import *
b=dict(F['00b19ab0'])['mcnd']; F.clear()
BD=re.search(r'struct Bd \{.*?\n',b).group(0)
Z={'a':'struct Bd { Vx a, b; Bd() { b.z2(); a.z2(); } };\n','b':'struct Bd { Vx a, b; Bd() { a.z2(); b.z2(); } };\n','c':'struct Bd { Vx a, b; Bd() { a.z2(); b = a; } };\n','d':'struct Bd { Vx a, b; Bd() { b.z2(); a = b; } };\n','e':'struct Bd { Vx a, b; Bd() { a.q = b.q = (Qd){0, 0, 0, 0}; } };\n','f':'struct Bd { Vx a, b; Bd() { b.q = a.q = (Qd){0, 0, 0, 0}; } };\n','g':'struct Bd { struct { float x[4]; } al; };\n',
'h':'struct Bd { Vx a, b; Bd() { Qd k = {0, 0, 0, 0}; a.q = k; b.q = k; } };\n','i':'struct Bd { Vx a, b; Bd() { Qd k = {0, 0, 0, 0}; b.q = k; a.q = k; } };\n'}
SW=['case 12: {','case 15: fn_00b17b78(t, r, o); break;','case 30: fn_00b197f0(t, r, o); break;','case 50: fn_00b1793c(t, r, o); break;']
P={'0':lambda t:t,
 '1':lambda t:t.replace('Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));','o->ad(fn_00b172ac(t, r));').replace('struct Ob : B0 { ','struct Ob : B0 { void ad(Rx* w) { if (w) fn_00c6ed08(&a40, Op(w)); } '),
 '2':lambda t:t.replace('Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));','Rx* w; if ((w = fn_00b172ac(t, r)) != 0) fn_00c6ed08(&o->a40, Op(w));'),
 '3':lambda t:t.replace("nt(","nt(").replace('Rx* w = fn_00b172ac(t, r); if (w)','Rx* w = (Rx*)fn_00b172ac(t, r); if (w)').replace('Rx* fn_00b172ac(','void* fn_00b172ac('),
 '4':lambda t:t.replace('if (w) fn_00c6ed08(&o->a40, Op(w));','if (w == 0) break; Op q(w); fn_00c6ed08(&o->a40, q);'),
 '5':lambda t:t.replace('Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); }','Op(Rx* q) { p = q; if (q) fn_00b2df78(q); }'),
 '6':lambda t:t.replace('Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); }','Op(Rx* q) : p(q) { if (q) fn_00b2df78(q); }'),
 '7':lambda t:t.replace('case 12: {','default: break; case 12: {').replace('enum Ek { E0, E99 = 99 };','enum Ek { E12 = 12, E15 = 15, E30 = 30, E50 = 50 };'),
 '8':lambda t:t.replace('virtual Ek kd();','virtual u32 kd();'),
 '9':lambda t:t.replace('virtual Ek kd();','virtual int kd();').replace('switch (r->kd())','switch ((u32)r->kd())')}
for z,v in Z.items(): add('z'+z,b.replace(BD,v))
for p,f in P.items(): add('p'+p,f(b))
if __name__=='__main__': main()
