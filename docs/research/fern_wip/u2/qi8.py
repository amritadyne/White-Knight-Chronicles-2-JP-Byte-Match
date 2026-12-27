exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='''struct Gr; struct Vw { void* a; void* b; void* c; }; extern "C" { u8 fn_00ae4d4c(Gr*, u16*, u16*, u16*); void fn_00ae3b08(Gr*, u32*, u16, u16); void fn_00ae4e2c(Gr*, u16); u8 fn_00ae4ec4(Gr*, u32*, int, u16, u16); void fn_00b20fdc(void*, u32, u32, u16, u32); }
'''
h=h.replace('void fn_00ae3b08','u8 fn_00ae3b08')
for sw in ('switch (t) { case 4: case 7: case 8: case 9: case 11: if (fn_00ae4ec4(g, &v, 1, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); FF','switch (t) { default: fn_00ae4e2c(g, l); break; case 5: case 6: case 10: case 12: if (fn_00ae3b08(g, &v, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); break; case 4: case 7: case 8: case 9: case 11: if (fn_00ae4ec4(g, &v, 1, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); break; }','switch (t) { case 5: case 6: case 10: case 12: if (fn_00ae3b08(g, &v, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); break; case 4: case 7: case 8: case 9: case 11: if (fn_00ae4ec4(g, &v, 1, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); break; default: fn_00ae4e2c(g, l); break; }'):
 if 'FF' in sw: sw=sw.replace('FF','case 5: case 6: case 10: case 12: if (fn_00ae3b08(g, &v, k, l)) fn_00b20fdc(o, *(u32*)&n->b, *(u32*)&n->c, t, v); break; default: fn_00ae4e2c(g, l); break; }')
 for v in ('u16 t, k, l; u32 v;','u32 v; u16 t, k, l;'):
  O.append((h,'void* o = n->a; '+v+' while (fn_00ae4d4c(g, &t, &k, &l)) { '+sw+' }'))
  O.append((h,'void* o = n->a; u16 t, k, l; while (fn_00ae4d4c(g, &t, &k, &l)) { u32 v; '+sw+' }'))
A('00b13c18','void* p, Gr* g, Vw* n','PvP2GrP2Vw',O,'void',900)
