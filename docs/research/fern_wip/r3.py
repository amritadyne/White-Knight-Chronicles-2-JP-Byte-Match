import r2; from r2 import *
s=dict(F['00b1d394']); F.clear()
b0=s['10']; m0='while (r->nx(0)) { if (r->kd() == 44) {'
i=b0.index(m0); j=b0.index(' break; } } r->lv(); fn_00b23834'); body=b0[i+len(m0):j]
O_={'a':'bool go = true; while (go && r->nx(0)) { switch (r->kd()) { case 44: { BODY go = false; break; } } }',
'b':'bool d = false; while (!d && r->nx(0)) { if (r->kd() == 44) { BODY d = true; } }',
'c':'bool d = false; while (r->nx(0)) { if (r->kd() == 44) { BODY d = true; } if (d) break; }',
'd':'for (bool go = true; go; ) { if (!r->nx(0)) break; if (r->kd() == 44) { BODY go = false; } }',
'e':'bool go = r->nx(0); while (go) { if (r->kd() == 44) { BODY break; } go = r->nx(0); }',
'f':'while (r->nx(0)) { switch (r->kd()) { case 44: { BODY goto dn; } } } dn: ;',
'g':'bool d = false; do { if (!r->nx(0)) break; if (r->kd() == 44) { BODY d = true; } } while (!d);'}
DL={'0':'','1':'struct At { u16 k, b, x; bool nx(Rd* r) { return fn_00ae4d4c(r, &k, &x, &b); } };\n'}
for k,o in O_.items():
  for d in DL:
    for top in (0,1):
      bd=body
      if d=='1': bd=bd.replace('u16 k, b, x; u32 v;','At t_; u32 v;').replace('fn_00ae4d4c(r, &k, &x, &b)','t_.nx(r)').replace('switch (k)','switch (t_.k)').replace('fn_00ae4e2c(r, b)','fn_00ae4e2c(r, t_.b)')
      dc='At t_; u32 v;' if d=='1' else 'u16 k, b, x; u32 v;'
      t=b0[:i]+(dc+' ' if top else '')+o.replace('BODY',bd.replace(dc,'') if top else bd)+' r->lv(); fn_00b23834'+b0[j+len(' break; } } r->lv(); fn_00b23834'):]
      if d=='1': t=t.replace('stub_G* f(',DL['1']+'stub_G* f(')
      F.setdefault('00b1d394',[]).append((k+d+str(top),t))
if __name__=='__main__': main()
