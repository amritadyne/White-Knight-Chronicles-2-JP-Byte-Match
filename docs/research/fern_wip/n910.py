import os,sys,difflib; S=os.environ['S']; sys.path.insert(0,S); from n909 import *
TG=bat.target(NA)
def dl(O): return sum(1 for l in difflib.unified_diff(TG,O,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
def ev(J,pat=r'lwz r30,116\(r1\)',top=20,out='w_pm'):
  def one(j):
    try: O=comp(YR,j[0],['-O2'])
    except Exception as e: return (9999,'',j[1])
    if not O: return (9999,'',j[1])
    return (dl(O),'*' if any(re.match(pat,x) for x in O) else '',j[1])
  with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
  o=sorted(range(len(J)),key=lambda k:R[k][0]); 
  print([R[k] for k in o[:top]]); print('pat:',[R[k] for k in o if R[k][1]][:top]); open(S+'/%s.cpp'%out,'w').write(J[o[0]][0]); return R
DV['0']='if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; }'
DO='if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; }'
DV['r']='if (0 < m_4 && m_4 < (u32)-1) --m_4; Fb* r_ = m_4 == 0 ? this : 0; return r_; }'
LV['0']=DEC; LV['e']='delete (p != 0 ? p->dec() : 0);'; LV['m']='Fb* q = p; if (q != 0) { q = q->dec(); delete q; }'
if __name__=='__main__':
  J=[(base(RR[a],rp((DEC,LV[l])),rp((DO,DV[d]))),a+l+d) for a in ('0','mp') for l in LV for d in DV]
  ev(J)
