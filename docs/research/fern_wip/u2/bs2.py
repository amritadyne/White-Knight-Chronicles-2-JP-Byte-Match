from rr3 import *
V=[];N=[]
H='struct Bs { %s int lo, hi; }; enum Er { E0, E3 = 3 };\n'
LP=['r->w[i + 1] = (b->w[i] >> (32 - s)) | ((b->w[i + 1] << s) | a->w[i + 1]);','r->w[i + 1] = (b->w[i] >> (32 - s)) | (a->w[i + 1] | (b->w[i + 1] << s));','{ int x = a->w[i + 1] | (b->w[i + 1] << s); r->w[i + 1] = (b->w[i] >> (32 - s)) | x; }','{ r->w[i + 1] = a->w[i + 1] | (b->w[i + 1] << s); r->w[i + 1] |= b->w[i] >> (32 - s); }','{ int y = b->w[i] >> (32 - s); r->w[i + 1] = y | (a->w[i + 1] | (b->w[i + 1] << s)); }']
for w,ac in (('int w[8];',lambda x:x),('u8 d[32];',lambda x:re.sub(r'(\w)->w\[([^\]]*)\]',r'((int*)\1->d)[\2]',x)),('struct { int v[8]; } w;',lambda x:re.sub(r'(\w)->w\[',r'\1->w.v[',x)),('int w[8]; int& at(int i) { return w[i]; } int at(int i) const { return w[i]; }',lambda x:re.sub(r'(\w)->w\[([^\]]*)\]',r'\1->at(\2)',x)),('int w[8]; ',lambda x:re.sub(r'(\w)->w\[([^\]]*)\]',r'*(\2 + \1->w)',x))):
 for lp in LP:
  for sg in ('int s = b->lo - a->lo;','u32 s = b->lo - a->lo;'):
   for u in ('int','u32'):
    hi='r->hi = b->hi >= a->hi ? b->hi : a->hi;'
    G=sg+' r->w[0] = a->w[0] | (b->w[0] << s); for (%s i = 0; i < 7; i++) %s '%(u,lp)
    E='for (%s i = 0; i < 8; i++) r->w[i] = a->w[i] | b->w[i]; r->lo = a->lo; '%u
    for c in (0,1):
     x='if (a->lo == b->lo) { %s%s } else if (a->lo < b->lo) { %s r->lo = a->lo; %s } else { %s r->lo = b->lo; %s }'%(E,hi,G,hi,G,hi) if c==0 else 'if (a->lo < b->lo) { %s r->lo = a->lo; %s } else if (a->lo > b->lo) { %s r->lo = b->lo; %s } else { %s%s }'%(G,hi,G,hi,E,hi)
     V.append(H%w+'Er f(Bs* r, const Bs* a, const Bs* b) { if (r == 0 || a == 0 || b == 0) return E3; '+ac(x)+' return E0; }'); N.append((w[:12],LP.index(lp),sg[:3],u,c))
r,D=bat.score('00a2de14',V); o=sorted(range(len(r)),key=lambda i:r[i]); print([(r[i],)+N[i] for i in o[:14]]); bat.show('00a2de14',D[o[0]],1500); open(S+'/u2/last_00a2de14.cpp','w').write(V[o[0]])
