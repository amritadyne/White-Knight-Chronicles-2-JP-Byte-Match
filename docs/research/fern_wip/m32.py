exec(open(__import__('os').environ['S']+'/m30.py').read().split('DF=')[0])
fs=[]
IN=['int z = 0; pv = z; nx = z; v = d; k = z;','u32 z = 0; pv = z; nx = z; v = d; k = z;','u16 z = 0; pv = z; nx = z; v = d; k = z;','pv = 0; nx = 0; v = d; *(int*)&k = 0;','pv = 0; nx = 0; v = d; k = false;','lnk(0, 0); v = d; k = 0;','pv = 0; nx = 0; v = d; k = 0;','set(d, 0, 0, 0);']
for kty,vt,ini,lp,tl,cty,un in itertools.product(('u32 k;','int k;','union { u32 k; void* kp; };','struct Kz { u32 q; } kz;'),('u32',),IN,('for (u32 i = 0; i < cap; i++) { p[i].init(df); }','for (u32 i = 0; i < cap; i++) { b->d[i].init(df); }','for (u32 i = 0; i < cap; i++) { En& e = p[i]; e.init(df); }','for (u32 i = 0; i != cap; i++) { p[i].init(df); }','for (u32 i = 0; i < cap; i++, p++) { p->init(df); }'),('f.clear(); u.clear(); cap = 0;',),('cap','(u32)cap'),(0,1)):
    if 'kz' in kty: ini=ini.replace('k = z','kz.q = z').replace('k = 0','kz.q = 0').replace('&k','&kz').replace('k = false','kz.q = false')
    if 'k1' in kty: ini=ini.replace('k = pv','k1 = pv').replace('k = 0','k1 = k2 = 0').replace('k = nx','k1 = nx')
    s='struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };\nextern "C" void fn_0002b8ec(K, void*, u32);\n'
    s+='struct En { VT v; %s u16 nx; u16 pv; void lnk(u16 a, u16 b) { pv = a; nx = b; } void set(u32 a, int kk, int c, int e) { pv = c; nx = e; v = a; k = kk; } void clr() { pv = 0; nx = 0; } void init(VT d) { %s } };\nstruct Bl { En* d; };\nstruct Li { u16 hd, tl, n; void clear() { n = 0; hd = 0; tl = 0; } };\n'%(kty,ini)
    s+='struct Ta { Li u; Li f; Bl* b; u32 ex; u8 id; u8 q; u16 cap; VT df; void reset() { f.clear(); u.clear(); cap = 0; } void close() { if (b) { En* p = b->d; %s if (b->d) fn_0002b8ec(K(id), b->d, (cap * 14) & ~1); b = 0; } ex = 0; %s } };\n'%(lp.replace('< cap','< '+cty),tl)
    if 'kz' in kty: s=s.replace(' k = kk',' kz.q = kk')
    if un: s=s.replace('struct Li { u16 hd, tl, n; void clear() { n = 0; hd = 0; tl = 0; } };','struct Li { u16 hd, tl, n; void clear() { n = 0; hd = tl = 0; } };')
    s+='struct T { u32 v; Ta t; };\nextern "C" void @(T* p) { p->t.close(); }\n'
    fs.append(s.replace('VT',vt))
r=Q('00c2c404',fs,D=60); print(r[3][-1200:] if r[0] else '')
