import os,re,itertools
S=os.environ['S']
exec(open(S+'/u2/i.py').read().split('# record writers')[0])
O=[]
D='struct N8 { char p[8]; u32 f_8; }; struct G1 { char p[16]; N8* f_16; }; extern G1 g_01538a80_;\n'
L='if ((int)g_01538a80_.f_16->f_8 >= 0) { %s v7 = (%s)g_01538a80_.f_16; for (;;) { %s u32 v0 = FIELD(u32, FIELD(u32, v7, 4), 8); v7 = (%s)FIELD(u32, v7, 4); if ((int)v0 < 0) break; } }'
for ty in ('void*','u32','N8*','char*'):
  for sig,m in (('void** o','PPv'),('u32* o','Pj'),('void* o','Pv'),('u32 o','j')):
    for st in ('FIELD(u32, o, 0) = (u32)v7; o = (T)((char*)o + 4); n++;','n++; FIELD(u32, o, 0) = (u32)v7; o = (T)((char*)o + 4);','FIELD(u32, o, n * 4) = (u32)v7; n++;'):
      O.append(D+'int f(%s) { int n = 0; %s return n; }\n// as ._Z1f%s 00a93740\n'%(sig,L%(ty,ty,st.replace('(T)','(%s)'%sig[:-2]),ty),m))
go('00a93740',O)
x,D=bat.score('00a93740',O); print(x)
