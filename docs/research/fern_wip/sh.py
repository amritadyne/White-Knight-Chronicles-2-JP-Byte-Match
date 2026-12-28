"shape score: difflib over instructions with registers removed"
import sys,re,difflib; from concurrent.futures import ThreadPoolExecutor
import bat; from dual_c import comp
def nz(l): return [re.sub(r'\b(r|f|v|cr)\d+\b',r'\1',x) for x in l]
def shape(addr,sym,J,flags,n=8):
  T=nz(bat.target(addr))
  def f(i):
    try: o=nz(comp(sym,J[i][0],flags))
    except Exception as e: return (9999,str(e)[:200],i)
    m=difflib.SequenceMatcher(None,T,o,False); d=sum(max(b-a,d-c) for t,a,b,c,d in m.get_opcodes() if t!='equal'); return (d,J[i][1]+':%d'%len(o),i)
  with ThreadPoolExecutor(n) as ex: return sorted(ex.map(f,range(len(J))))
