exec(open(__import__('os').environ['S']+'/m30.py').read().split('DF=')[0])
fs=[]
IN=['pv = 0; nx = 0; v = d; k = 0;','k = pv = nx = 0; v = d;','nx = pv = 0; v = d; k = 0;','v = d; k = nx = pv = 0;','clr(); v = d; k = 0;']
for kty,vt,ini,lp,tl,cty,un in itertools.product(('u32 k;','void* k;','int k;','struct { u16 k1, k2; };','float k;'),('u32','void*'),IN,('for (u32 i = 0; i < cap; i++) { p[i].init(df); }','for (u16 i = 0; i < cap; i++) { p[i].init(df); }','for (int i = 0; i < cap; i++) { p[i].init(df); }'),('f.clear(); u.clear(); cap = 0;','reset();'),('cap','(u32)cap'),(0,1)):
    if 'k1' in kty: ini=ini.replace('k = pv','k1 = pv').replace('k = 0','k1 = k2 = 0').replace('k = nx','k1 = nx')
    s='struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };\nextern "C" void fn_0002b8ec(K, void*, u32);\n'
    s+='struct En { VT v; %s u16 nx; u16 pv; void clr() { pv = 0; nx = 0; } void init(VT d) { %s } };\nstruct Bl { En* d; };\nstruct Li { u16 hd, tl, n; void clear() { n = 0; hd = 0; tl = 0; } };\n'%(kty,ini)
    s+='struct Ta { Li u; Li f; Bl* b; u32 ex; u8 id; u8 q; u16 cap; VT df; void reset() { f.clear(); u.clear(); cap = 0; } void close() { if (b) { En* p = b->d; %s if (b->d) fn_0002b8ec(K(id), b->d, (cap * 14) & ~1); b = 0; } ex = 0; %s } };\n'%(lp.replace('< cap','< '+cty),tl)
    if un: s=s.replace('struct Li { u16 hd, tl, n; void clear() { n = 0; hd = 0; tl = 0; } };','struct Li { u16 hd, tl, n; void clear() { n = 0; hd = tl = 0; } };')
    s+='struct T { u32 v; Ta t; };\nextern "C" void @(T* p) { p->t.close(); }\n'
    fs.append(s.replace('VT',vt))
r=Q('00c2c404',fs,D=60); print(r[3][-1200:] if r[0] else '')
