import nx6; from nx6 import *
F.clear()
for b in ('const u8* s = p + o; if (n > o) { if (o + k > n) k = n - o; fn_00ae5244(d, s, k); return k; } return 0;','const u8* s = p + o; u32 r = 0; if (n > o) { if (o + k > n) k = n - o; r = k; fn_00ae5244(d, s, r); } return r;','const u8* s = p + o; u32 r = 0; if (n > o) { r = k; if (o + k > n) r = n - o; fn_00ae5244(d, s, r); } return r;','const u8* s = p + o; u32 r = 0; if (n > o) { r = o + k > n ? n - o : k; fn_00ae5244(d, s, r); } return r;','const u8* s = p + o; u32 r = n > o ? (o + k > n ? n - o : k) : 0; if (r) fn_00ae5244(d, s, r); return r;','const u8* s = p + o; if (n > o) { u32 r = o + k <= n ? k : n - o; fn_00ae5244(d, s, r); return r; } else return 0;'):
  for t in ('u32 T::rd(void* d, u32 o, u32 k)','u32 T::rd(void* d, u32 o, u32 k) const'):
   tt=TT.replace('u32 k);','u32 k)%s;'%(' const' if 'const' in t else ''))
   F.setdefault('00ae4488',[]).append(('',__import__('mab').W0+z+stf('void','fn_00ae5244',['void*','const void*','u64'])+tt+t+' { %s }'%b+'\n// as ._ZN%s1T2rdEPvjj 00ae4488\n'%('K' if 'const' in t else '')))
H2=['struct Hd { u16 i, g; Hd(u16 a, u16 b) : i(a), g(b) {} Hd(const Hd& o) : i(o.i), g(o.g) {} };\n','struct Hd { u16 i, g; Hd(u16 a, u16 b) : i(a), g(b) {} ~Hd() {} };\n','struct Hd { u16 i, g; Hd() : i(0), g(0) {} Hd(u16 a, u16 b) : i(a), g(b) {} Hd(const Hd& o) : i(o.i), g(o.g) {} };\n','struct Hd { u16 i, g; Hd() : i(0), g(0) {} Hd(u16 a, u16 b) : i(a), g(b) {} };\n']
for hd in H2:
  G53='extern "C" { static __attribute__((noinline)) int fn_00ae53b0() { int r; __asm__("" : "=r"(r)); stub_any(); return r; } }\n'
  for b in ('for (u32 i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; Q(i, g) } Q(0, 0)','u32 i; for (i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; Q(i, g) } Q(0, 0)','for (u32 i = 0; i < 8; i++) if (t->o[i] == 0) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; Hd h(i, g); return h; } Q(0, 0)','Hd h(0, 0); for (u32 i = 0; i < 8; i++) if (t->o[i] == 0) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; h.i = i; h.g = g; break; } return h;'):
    for q in (r'return Hd(\1);',r'Hd h(\1); return h;',r'{ Hd h(\1); return h; }'):
      for sig in ('Hd f(Tb* t, Ob* o)','Hd* f(Hd* r, Tb* t, Ob* o)'):
        s=re.sub(r'Q\((.*?)\)',q,b); mg='P2TbP2Ob'
        if '*' in sig[:4]:
            s=re.sub(r'Q\((\w+), (\w+)\)',r'{ r->i = \1; r->g = \2; return r; }',b); mg='P2HdP2TbP2Ob'
            if 'Hd h' in s: continue
        C('00ae54ac',mg,z+VO+hd+TB+G53+sig+' { %s }'%s)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],16); print([(x[0],x[2][-7:-4]) for x in r][:8])
