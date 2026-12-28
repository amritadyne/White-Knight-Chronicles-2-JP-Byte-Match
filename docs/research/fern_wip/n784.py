import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n781 import *; import n776
H=n776.H; B=AI(ch('a','1','0','D',372)); PA='  pad_(fl);\n'
U='const Pf_0103d110& pf = uf_0103d110(lo);'; G='const Bs<char> g = pf.gr();'; K='  const E ks = pf.ts();\n'; Z="  const E e0 = mk('0', cv);\n"
X={'0':lambda t:t,
'nog':H(('const Bs<char> g','Bs<char> g')),
'cg':H((G,G+' const Bs<char>& cg = g;'),('q = g.','q = cg.')),
'gp':H((U,'const Bs<char>* gp; '+U),(G,G+' gp = &g;'),('q = g.','q = gp->')),
'e0k':H((K,''),(Z,K+Z)),
'e0first':H((Z,''),(K,Z+K)),
'kn':H(('const E ks','E ks'),('const E e0','E e0')),
'kr':H(('const E ks','const E& ks')),
'er':H(('const E e0','const E& e0')),
'cvl':H((Z,'  const Cv& c2 = cv;\n'+Z.replace('cv','c2'))),
'cvr':H((U,'const Cv& cv = this->cv; '+U)),
'cvv':H((U,'const Cv cv = this->cv; '+U)),
'th':H((U,'const Ng_0103d110* t = this; '+U)),
'blk':lambda t: t.replace(U,'').replace(G,'const Pf_0103d110& pf = uf_0103d110(lo); '+G),
'uf2':H((U,''),(G,G.replace('pf.','uf_0103d110(lo).')),(K,K.replace('pf.','uf_0103d110(lo).'))),
'pu':H(('  char* p = a;\n','  char* p = a; u32 du = (u32)p; du++;\n')),
'pp0':H(('else if (!sd) p = a;',"else if (!sd) p = a;"),('  char* p = a;\n','  char* const a0 = a; char* p = a0;\n')),
'pa0':H((U,'char* const a0 = a; '+U),('  char* p = a;\n','  char* p = a0;\n')),
'pa1':H((U,'char* const a0 = a; '+U),('  char* p = a;\n','  char* p = a0;\n'),('else if (!sd) p = a;',"else if (!sd) p = a0;")),
'pa2':H((U,'char* const a0 = a; '+U),('else if (!sd) p = a;',"else if (!sd) p = a0;")),
'pa3':H((U,'char* const a0 = a; '+U),('&a[31]','&a0[31]')),
'fl1':H(('  fl &= 0xe00;\n',''),(U,'fl &= 0xe00; '+U)),
'fr':H(('f.eq(l)','({ const Ii_0103d110& f2 = f; f2.eq(l); })')),
'lf':H(('if (f.eq(l)) ;','if (l.eq(f)) ;')),
'nopad':H((PA,'')),
'eqfr':H(('if (f.eq(l)) ;','if (eqq(f, l)) ;'),('struct Ng_0103d110 {','static inline bool eqq(const Ii_0103d110& a, const Ii_0103d110& b) { return a.eq(b); }\nstruct Ng_0103d110 {')),
'nefr':H(('!f.eqx(l)','nqq(f, l)'),('struct Ng_0103d110 {','static inline bool nqq(const Ii_0103d110& a, const Ii_0103d110& b) { return !a.eqx(b); }\nstruct Ng_0103d110 {')),
}
if __name__=='__main__':
  J=[]
  for k in X:
    try: J.append((X[k](B),k))
    except AssertionError as e: print(k,'missing')
  r=run(A,SY,J,['-O2']); print([x[:2] for x in r])
