"""d0s.py FILES: compiles the deleting destructors (D0) emitted by solved files with operator-delete classes 13/27/other and compares them with every unmatched function"""
import os,re,sys,glob; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp
FL='-O3 -fno-strict-aliasing -fno-exceptions'.split()
um=[l.split()[0] for l in open(S+'/um.txt') if re.match('[0-9a-f]{8}',l)]; done=set(open(S+'/m_new.txt').read().split())
T={}
for a in um:
  if a in done or int(a,16)<0xc80000: continue
  try: x=bat.target(a)
  except Exception: continue
  T.setdefault(len(x),[]).append((a,x))
nz=lambda O:[re.sub(r'\br\d+\b','r',l) for l in O]
for f in sys.argv[1:]:
  t=open(f).read(); cs=set(re.findall(r'ZN(\d+\w+?)[CD]\dE',' '.join(l for l in t.split('\n') if l.startswith('// as'))))
  cs|={'%d%s'%(len(c),c) for c in re.findall(r'\n(\w+)::~\1\(',t)}
  for c in cs:
    for cl in (13,27,None):
      s=t if cl is None else re.sub(r'(TM->de\(p, b->m_mem, )\d+',r'\g<1>%d'%cl,t)
      try: O=comp('_ZN%sD0Ev'%c,s,FL)
      except Exception: continue
      if not O: continue
      h=[(sum(1 for p,q in zip(O,x) if p!=q),a) for a,x in T.get(len(O),[])]
      for r in sorted(h)[:1]:
        if r[0]<len(O)*.5: print(os.path.basename(f),c,cl,len(O),r)
