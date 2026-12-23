import z5; from z5 import *
F.clear()
for i in (0,1,2,3,4,5):
  t=o5['0%d'%i]; 
  pt=re.search(r'template <class T> void put\(u16 ty, T v\) \{([^}]*)\}',t); b=pt.group(1)
  V={}
  V['a']=t.replace(pt.group(0),'template <class T> void put(u16 ty, const T& x) { T v = x;%s}'%b)
  V['b']=t.replace(pt.group(0),'template <class T> void pt2(u16 ty, T v) {%s} template <class T> void put(u16 ty, T v) { pt2<T>(ty, v); }'%b)
  V['c']=t.replace(pt.group(0),'template <class T> void pt2(u16 ty, T v) {%s} template <class T> void put(u16 ty, const T& v) { pt2<T>(ty, v); }'%b)
  V['d']=t.replace('Su s; s.b = rf; s.a = mp(fc); t->put<Su>(12, s); } }','Su s; s.b = rf; s.a = mp(fc); u16 w = s.w; t->put<u16>(12, w); } }')
  V['e']=t.replace('Su s; s.b = rf; s.a = mp(fc); t->put<Su>(12, s); } }','Su s; s.b = rf; s.a = mp(fc); t->put<u16>(12, s.w); } }')
  # extra int / u8 / u16 dead vars
  V['f']=t.replace('case 12: { int v;','case 12: { int v; int zz; (void)&zz;')
  V['g']=t.replace('case 12: { int v;','case 12: { int v; u16 zz; (void)&zz;')
  V['h']=t.replace('case 12: { int v;','case 12: { int v; u8 zz; (void)&zz;')
  V['i']=t.replace('t->put<u8>(7, 1); t->put<u8>(8, 5);','t->two(5);').replace('t->put<u8>(7, 1); t->put<u8>(8, 4);','t->two(4);').replace(' '+pt.group(0),' '+pt.group(0)+' void two(u8 z) { put<u8>(7, 1); put<u8>(8, z); }')
  V['j']=re.sub(r't->put<u8>\((\d), ([^;]*)\);',r't->pb(\1, \2);',t).replace(pt.group(0),pt.group(0)+' void pb(u16 ty, u8 v) { put<u8>(ty, v); }')
  V['k']=t.replace('t->put<u8>(3, mp(v))','{ u8 z = mp(v); t->put<u8>(3, z); }')
  V['l']=re.sub(r'case (\d+): \{ int v;',r'case \1: { int v;',t).replace('case 7: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { fc = v; hs = true; } break; }','case 7: if (fn_00ae4ec4(r, &w, 1, x, b)) { fc = w; hs = true; } break;').replace('case 8: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { rf = v; hs = true; } break; }','case 8: if (fn_00ae4ec4(r, &w, 1, x, b)) { rf = w; hs = true; } break;').replace(D3[i],D3[i]+' int w;')
  for k,v in V.items(): A_('00b5f340',str(i)+k,v)
if __name__=='__main__': main()
