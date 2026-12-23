import r3; from r3 import *
b=dict(F['00b1d394'])['f00']; F.clear()
w=re.search(r'while \(fn_00ae4d4c\(r, &k, &x, &b\)\) \{ (switch.*?break; \}) \}',b); sw=w.group(1)
C='fn_00ae4d4c(r, &k, &x, &b)'
E=sw.replace('case 1: {','case 1: {')
V={'a':'for (;;) { if (!%s) break; %s }'%(C,sw),
'b':'bool m; do { m = %s; if (m) { %s } } while (m);'%(C,sw),
'c':'for (;;) { bool m = %s; if (!m) break; %s }'%(C,sw),
'd':'again: if (%s) { %s goto again; }'%(C,sw),
'e':'for (;;) { if (%s) { %s continue; } break; }'%(C,sw),
'g':'while (1) { if (%s == false) goto ot; %s } ot: ;'%(C,sw),
'h':'for (bool m = %s; m; m = %s) { %s }'%(C,C,sw),
'i':'while (%s) { if (k == 1) { u32 v; r->v16(&v, 4); o->f16 = v; } else if (k == 2) { u32 v; r->v16(&v, 4); o->f20 = v; } else fn_00ae4e2c(r, b); }'%C}
for k,v in V.items(): F.setdefault('00b1d394',[]).append((k,b.replace(w.group(0),v)))
if __name__=='__main__': main()
