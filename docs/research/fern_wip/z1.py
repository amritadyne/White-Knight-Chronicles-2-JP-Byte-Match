import y9; from y9 import *
F.clear()
TY={'a':'struct Su { union { u16 w; struct { u8 a, b; }; }; };\n','b':'struct Su { union { u16 w; struct { u16 a : 8, b : 8; }; }; };\n','c':'union Su { u16 w; struct { u16 a : 8, b : 8; }; };\n','d':'union Su { u16 w; struct { u8 a, b; }; };\n','e':'struct Su { u16 w; void sa(u32 v) { w = (w & 0xff) | (v << 8); } void sb(u32 v) { w = (w & ~0xff) | (v & 0xff); } };\n','f':'struct Su { union { u16 w; }; void sa(u32 v) { w = (w & 0xff) | (v << 8); } void sb(u32 v) { w = (w & ~0xff) | (v & 0xff); } };\n','g':'struct Su { u16 w; void sa(u8 v) { w = (w & 0xff) | (v << 8); } void sb(u8 v) { w = (w & ~0xff) | v; } };\n','h':'struct Su { union { u16 w; u8 c[2]; }; void sa(u8 v) { w = (w & 0xff) | (v << 8); } void sb(u8 v) { w = (w & ~0xff) | v; } };\n','i':'struct Su { u16 a : 8, b : 8; Su() { *(u16*)this = 0; } };\n','j':'struct Su { u32 a : 8, b : 8; };\n'}
for k,ty in TY.items():
  for vk,(d,u) in {'0':('Su s; s.w = 0;','s.b = rf; s.a = mp(fc); t->put<Su>(12, s);'),'1':('Su s; s.w = 0;','s.b = rf; s.a = mp(fc); t->put<u16>(12, s.w);'),'2':('Su s = {0};','s.b = rf; s.a = mp(fc); t->put<Su>(12, s);')}.items():
    if k in 'efgh': u=u.replace('s.b = rf','s.sb(rf)').replace('s.a = mp(fc)','s.sa(mp(fc))')
    if k in 'i': d='Su s;'; u=u.replace('<u16>(12, s.w)','<u16>(12, *(u16*)&s)')
    if k=='j': d='Su s; s.a = 0; s.b = 0;'
    t=b1.replace(TB,u).replace('struct Hd {',ty+'struct Hd {',1)
    A_('00b5f340',k+vk,t.replace(HD,d+' '+HD.replace('u16 k, b, x;',D3[3])))
if __name__=='__main__': main()
