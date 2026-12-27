exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/bs/00b6bb54.cpp').read(); V=[]
ini='f12 = 0; f8 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f4 = 0; f24 = 0;'; assert ini in s
for t in ('u32 f0;','void* f0;','int f0;'):
 for o in (ini,'f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0;','f24 = 0; f0 = 0; f4 = 0; f12 = 0; f8 = 0; f16 = 0; f20 = 0; f28 = 0;','f12 = 0; f8 = 0; f4 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f24 = 0;','f12 = 0; f8 = 0; f4 = 0; f16 = 0; f20 = 0; f28 = 0; f0 = 0; f24 = 0;'):
  V.append(s.replace('u8 f0;',t).replace(ini,o))
go('00b6bb54',V,'u2_00b6bb54.cpp')
s=open(S+'/bs/00b5eab8.cpp').read(); go('00b5eab8',[s.replace('u8 k =',t) for t in ('u32 k =','int k =')]+[s.replace('u8 k = fn_00b5df7c(o, x, 25, y, &n); s += al(n * 16 + al(n * 2) + 32 + k * 4);',x) for x in ('u32 k = fn_00b5df7c(o, x, 25, y, &n) * 4; s += al(n * 16 + al(n * 2) + 32 + k);','u32 k = al(fn_00b5df7c(o, x, 25, y, &n) * 4 + 32 + n * 16 + al(n * 2)); s += k;')],'u2_00b5eab8.cpp')
s=open(S+'/bs/00b45ed8.cpp').read(); o='(k->s | 0x2000) | (u8)k->b[2] << 16 | (u8)k->b[3] << 24'; assert o in s
V=[s.replace(o,'(k->s | 0x2000) | %s | %s'%(x,y)) for x in ('((k->b[2] << 16) & 0xff0000)','(k->b[2] & 255) << 16','((u8)k->b[2] << 16 & 0xff0000)','((u32)k->b[2] << 16 & 0xff0000)','(u32)(k->b[2] & 255) << 16') for y in ('(u8)k->b[3] << 24','k->b[3] << 24','(u32)(k->b[3] & 255) << 24')]
V+=[v.replace('signed char b[4]','u8 b[4]') for v in V]
go('00b45ed8',V,'u2_00b45ed8.cpp')
s=open(S+'/bs/00b2ee00.cpp').read(); e='E* e = b2(&g.z, i);'
V=[s.replace(e,x) for x in ('E* t = g.e; E* e = t + i;','E* e = g.e + i;','E* e = &g.e[i];','E* e = (E*)(i * sizeof(E) + (u32)g.e);','u32 t = (u32)g.e; E* e = (E*)(t + i * sizeof(E));','E* e = (E*)((char*)g.e + i * sizeof(E));','E* e = i + g.e;','G* q = &g; E* e = q->e + i;','E* e = bb(g.e, i);','E* t = &g.e[0]; u32 o = i * sizeof(E); E* e = (E*)(o + (u32)t);')]
V+=[v.replace('struct G { int z; E e[32]; };','struct G { int z; struct { E e[32]; E& at(u8 i) { return e[i]; } } e; };').replace('g.e','g.e.e') for v in V]
go('00b2ee00',V,'u2_00b2ee00.cpp')
