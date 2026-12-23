import r3; from r3 import *
F.clear()
hd=b0[:b0.index('stub_G* f(')]; tl='\n// as ._Z1fPvP2Rd 00b1d394\n'
dc='u16 k, b, x; u32 v;'
K1='struct Kx { Rd* r; Kx(Rd* q) : r(q) { r->en(); } bool nx() { return r->nx(0); } int kd() { return r->kd(); } ~Kx() { r->lv(); } };\n'
BD=body
V={
'ret':'static inline void rd1(void* t, Rd* r, stub_G* o) { r->en(); while (r->nx(0)) { switch (r->kd()) { case 44: { %s r->lv(); return; } } } r->lv(); }\nstub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; rd1(t, r, o); fn_00b23834(o); return o; }'%BD,
'find':'static inline bool fd(Rd* r, int k) { while (r->nx(0)) { if (r->kd() == k) return true; } return false; }\nstub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); if (fd(r, 44)) { %s } r->lv(); fn_00b23834(o); return o; }'%BD,
'findw':'static inline bool fd(Rd* r, int k) { while (r->nx(0)) { if (r->kd() == k) return true; } return false; }\nstub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); while (fd(r, 44)) { %s break; } r->lv(); fn_00b23834(o); return o; }'%BD,
'sw':'stub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); while (r->nx(0)) { switch (r->kd()) { case 44: %s break; default: continue; } break; } r->lv(); fn_00b23834(o); return o; }'%('{ '+BD+' }'),
'for':'stub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); for (;;) { if (!r->nx(0)) break; if (r->kd() != 44) continue; %s break; } r->lv(); fn_00b23834(o); return o; }'%BD,
'do':'stub_G* f(void* t, Rd* r) { stub_G* o = new stub_G; r->en(); bool h; do { h = r->nx(0); } while (h && r->kd() != 44); if (h) { %s } r->lv(); fn_00b23834(o); return o; }'%BD}
for k,v in V.items():
  for top in (0,1):
    t=hd+(v.replace(dc,'',1).replace('stub_G* o = new','%s stub_G* o = new'%dc) if top and k!='ret' else v)+tl
    if top and k=='ret': t=hd+v.replace(dc,'',1).replace('r->en();',dc+' r->en();',1)+tl
    F.setdefault('00b1d394',[]).append((k+str(top),t))
if __name__=='__main__': main()
