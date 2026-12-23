import y8; from y8 import *
b1=dict(F['00b5f340'])['b0T']; F.clear()
TB=T3['b'][0]; assert TB in b1
HD='t->cur->cnt = 0; t->cur->pm = t->al(0); u32 fc = 7; u32 rf = 0; bool hs = false; u16 k, b, x;'; assert HD in b1
D3=['u16 %s, %s, %s;'%p for p in itertools.permutations('kxb')]
SS2={'u':('u16 s = 0;','s = (s & 0xff00) | (rf & 0xff); s = (s & 0xff) | ((mp(fc) & 0xff) << 8); t->put<u16>(12, s);'),
'v':('u32 s = 0;','s = (s & ~0xff) | (rf & 0xff); s = (s & 0xff) | ((mp(fc) & 0xff) << 8); t->put<u16>(12, s);'),
'w':('u16 s = 0;','s = (s & ~0xff) | (u8)rf; s = (u8)s | ((u8)mp(fc) << 8); t->put<u16>(12, s);'),
'x':('Sb s; s.a = 0; s.b = 0;','s.b = rf; s.a = mp(fc); t->put<Sb>(12, s);'),
'y':('St s = {0, 0};','s.b = rf; s.a = mp(fc); t->put<St>(12, s);'),
'z':('Su s; s.w = 0;','s.b = rf; s.a = mp(fc); t->put<Su>(12, s);')}
SUU='struct Su { union { u16 w; struct { u8 a, b; }; }; };\n'
for sk,(d,u) in SS2.items():
  t=b1.replace(TB,u).replace('struct Hd {',SUU+'struct Hd {',1)
  for i,p in enumerate(D3):
    A_('00b5f340',sk+str(i),t.replace(HD,d+' '+HD.replace('u16 k, b, x;',p)))
if __name__=='__main__': main()
