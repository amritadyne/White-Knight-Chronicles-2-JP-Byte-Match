import bat,os,re,itertools
S=os.environ['S']; t=open(S+'/keep/hj_00e0a100.cpp').read()
V=[];K=[]
for ty,m in [('u64','y'),('PS','2PS'),('Op*','P2Op')]:
  for callee in itertools.product([0,1],repeat=3):
    for ex in ['En& r = *e;','']:
      u=t
      if ty=='PS': u=u.replace('struct Op;','struct Op; struct PS { u64 a; };')
      u=u.replace('void Wo::re(Op* o','void Wo::re(%s o'%ty)
      pro=ty if ty!='Op*' else 'u64'
      A=['ad(Op* o, int k)','fn_00cb4e50(Op* o)','fn_00e2f5c8(void* s, Op* o']
      if ty!='Op*':
        u=u.replace('Op* o',ty+' o')
        if sum(callee) : 
            if ty=='PS': continue
            for c,a in zip(callee,A):
                if c: u=u.replace(a.replace('Op*',ty),a.replace('Op*','u32'))
      else:
        for c,a in zip(callee,A):
            if c: u=u.replace(a,a.replace('Op*','u64'))
        u=u.replace('r.ad(o,','r.ad(%so,'%('(u64)' if callee[0] else '')).replace('fn_00cb4e50(o)','fn_00cb4e50(%so)'%('(u64)' if callee[1] else '')).replace('fn_00e2f5c8(m_8, o,','fn_00e2f5c8(m_8, %so,'%('(u64)' if callee[2] else ''))
      if not ex: u=u.replace('En& r = *e;','').replace('r.ad','e->ad').replace('r.rm','e->rm').replace('o, r)','o, *e)')
      V.append(re.sub(r'// as \S+','// as ._ZN2Wo2reE'+m+'P2En',u)); K.append((ty,callee,ex))
r,D=bat.score('00e0a100',V)
for x in sorted(zip(r,K))[:8]: print(x)
