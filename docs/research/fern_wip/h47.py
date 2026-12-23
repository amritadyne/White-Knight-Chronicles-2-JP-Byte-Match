from h33 import *
V=open(os.environ['S']+'/h46.py').read().split("V='''")[1].split("'''")[0]
Z='VF4(0.0f)'
T={}
for qt in ('u32','char*'):
 V_=V.replace('char* q',qt+' q')
 for ty,at in {'c':'*(float*)((char*)a->q + (int)(((u32)(i) << 4) + K) + 12)','e':'((float*)((char*)a->q + (int)(((u32)(i) << 4) + K)))[3]','p':'((float*)(a->q + (int)(i * 16 + K)))[3]'}.items():
  for fn,(sg,r) in {'f':('float F(A* a, u32 i, V2* v, float f)','return f;'),'v':('void F(A* a, u32 i, V2* v)','return;')}.items():
    zz=f'v->x({Z}); v->y({Z}); v->z({Z});'
    g=lambda k: at.replace('K',str(3056+4*k))
    s=' '.join(f'((float*)v)[{k}] = {g(k)};' for k in range(3))
    for bn,b in {'a':f'if (a->q && i <= 3) {{ {s} }} else {{ {zz} }} {r}','b':f'if (!a->q || i > 3) {{ {zz} {r} }} {s} {r}','d':f'if (!(a->q && i <= 3)) {{ {zz} }} else {{ {s} }} {r}'}.items():
      T[qt[0]+ty+fn+bn]=H+'}\n'+V_+'extern "C" {\n'+sg.replace('F(','fn_00410238(')+' { '+b+' }\n}\n'
if __name__=='__main__':
  go(0x410238,T,6); open("build/try/ke/w4.cpp","w").write(T["ccfb"])
  T={}
  for k,b in {'a':f'if (!a->q) {{ v.x({Z}); v.y({Z}); }} return v;','b':f'if (a->q) return v; v.x({Z}); v.y({Z}); return v;','c':f'V2 r = v; if (!a->q) {{ r.x({Z}); r.y({Z}); }} return r;','d':f'V2 r = v; if (a->q) return r; r.x({Z}); r.y({Z}); return r;','e':f'V2 r; r = v; if (a->q) return r; r.x({Z}); r.y({Z}); return r;'}.items():
    for sn,sg in {'v':'V2 F(A* a, V2 v)','vf':'vf4 F(A* a, V2 v)','vq':'vf4 F(A* a, vf4 v)','p':'vf4 F(A* a, vf4 v)','qq':'vf4 F(A* a, vf4 v)'}.items():
      b_=b
      if sn=='vf': b_=b.replace('return v;','return v.m;').replace('return r;','return r.m;')
      if sn=='vq': b_='V2 w(v); '+b.replace('v.x','w.x').replace('v.y','w.y').replace('return v;','return w.m;').replace('return r;','return r.m;').replace('= v;','= w;')
      if sn=='p': b_=re.sub(r'\bv\b','(*(V2*)&v)',b).replace('return (*(V2*)&v)','return v').replace('return r;','return r.m;')
      if sn=='qq': b_=re.sub(r'\bv\.','pv->',b).replace('return r;','return r.m;'); b_='V2* pv = (V2*)&v; '+b_
      T[sn+k]=H+'}\n'+V+'extern "C" {\n'+sg.replace('F(','fn_0040ffe8(')+' { '+b_+' }\n}\n'
  go(0x40ffe8,T,8); open('build/try/ke/ff.cpp','w').write(T['pb'])
