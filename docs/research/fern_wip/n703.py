import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n702 import *
base=[t for t,n in K if n=='b000'][0]
i=base.index('  E peek() const'); j=base.index('  void inc()')
base=base.replace('{ Sb_%s* b; bool got; E val;'%a,'{ @D'); assert '@D' in base
DD={'c':('Sb_%s* b; bool got; E val;'%a,M+'->'),'m':('mutable Sb_%s* b; mutable bool got; mutable E val;'%a,''),'n':('Sb_%s* b; mutable bool got; mutable E val;'%a,'')}
P={
'0':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) @b = 0; else @val = tc(m); @got = true; return val; }',
'1':'E peek() const { int m; if (@b == 0 || eqi(eof_(), m = @b->sgetc())) @b = 0; else @val = tc(m); @got = true; return @val; }',
'2':'E peek() const { Ii_A* t = (Ii_A*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }',
'3':'E peek() const { Ii_A* t = (Ii_A*)this; int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return val; }',
'4':'E peek() { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) b = 0; else val = tc(m); got = true; return val; }',
'5':'E peek() const { Ii_A& t = *(Ii_A*)this; int m; if (t.b == 0 || eqi(eof_(), m = t.b->sgetc())) t.b = 0; else t.val = tc(m); t.got = true; return t.val; }',
}
EQS={'0':None,'1':'if (!got) @peek(); if (!r.got) ((Ii_A&)r).peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0);'}
SO={'0':None,'1':'E operator*() const { if (!got) @peek(); return val; }'}
Q=[]
for d in DD:
 for p in P:
  for e in EQS:
   for s in SO:
    if p=='4' and (e=='0' or s=='0'): continue
    t=base[:0]+base; i=t.index('  E peek() const'); j=t.index('  void inc()'); t=t[:i]+'  '+P[p]+'\n'+t[j:]
    if EQS[e]: t=t.replace('if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0);',EQS[e])
    if SO[s]: t=t.replace('E operator*() const { if (!got) peek(); return val; }',SO[s])
    t=t.replace('@D',DD[d][0]).replace('@',M+'->' if (e=='1' or s=='1') and d!='c' and False else DD[d][1]) if d=='c' else t.replace('@D',DD[d][0]).replace('@peek',M+'->peek').replace('@','')
    Q.append((t.replace('_A','_'+a),d+p+e+s))
if __name__=='__main__':
  r=shape(a,sy,Q,['-O2']); print([x[:2] for x in r][:24],str(r[-1])[:200]); print(run(a,sy,Q,['-O2'])[:2])
