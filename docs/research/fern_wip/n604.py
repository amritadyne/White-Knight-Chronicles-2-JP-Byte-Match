import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n603 import *
G1='getint(f, l, 0, 59, t[0])'
i=t0.index(G1); e0=t0.rfind('++f;',0,i); e1=t0.index('return f;',i)
print(t0[e0-60:e1+12])
B3={'0':'*st |= G;','a':'int r = G; *st |= r;','b':'int r = G; int o = *st; o |= r; *st = o;','c':'int o; int r = G; o = *st; o = o | r; *st = o;','d':'int o = 0; int r = G; o = *st; o |= r; *st = o;','e':'int r = G; *st |= r; int q = *st; (void)q;','f':'int r = G; int o = *st; *st = o | r; if (o) ;','g':'int o = *st; o = G; int p = *st; p |= o; *st = p;','h':'oo(*st, G);','i':'*st = *st | oi(G);','j':'os(st, G);','k':'int r = G; int o = *st; if (r) o |= r; *st = o;','l':'int r = G; int o = *st; asm("" : : ); o |= r; *st = o;','m':'int r = G; st[0] = st[0] | r | 0;','n':'int r = G; for (int k = 0; k < 1; k++) st[k] |= r;','o':'int r = G; int o = *st; o |= r; *st = o; o = 0;','p':'int o = G; o |= *st; *st = o;','q':'int o = G; *st = o |= *st;','r':'int r = G; s |= r;'}
TA={'0':'','1':'if (*st) ;','2':'e_ = *st;','3':'int e = *st; if (e != 0) e = 1;','4':'{ int e = *st; for (; 0; ) e++; }','5':'if (*st != 0 && *f != 0) ;'}
AL='static inline int& oo(int& a, int b) { return a |= b; } static inline int oi(int a) { return a; } static inline void os(int* a, int b) { int c = *a; c |= b; *a = c; }\n'
J=[]
for w in ('*st |= 2;',):
 for b,bb in B3.items():
  for ta,tt in TA.items():
   for h in (0,1,2):
    body='++f; '+bb.replace('G',G1.replace('f, l','f, l'))+' } else *st |= 2;\n  '+tt+' '
    t=t0[:e0]+body+t0[e1:]
    t=t.replace('struct Tg_',AL+'struct Tg_',1)
    if ta=='2': t=t.replace('const {\n  ','const {\n  int e_; ')
    if b=='r': t=t.replace('const {\n  ','const {\n  int& s = *st; ')
    if h==1: t=t.replace('*st |= getint(f, l, 0, 23','int z_ = getint(f, l, 0, 23').replace('t[2]);','t[2]); *st |= z_;')
    if h==2: t=re.sub(r'\*st \|= (getint\([^;]*\));',r'oo(*st, \1);',t)
    J.append((t,b+ta+str(h)))
if __name__=='__main__': 
  r=run(a,sy,J,['-O2']); print([z[:2] if z[0]<9000 else (z[0],z[1][:200]) for z in r][:10]); print(r[-1][1][:300])
