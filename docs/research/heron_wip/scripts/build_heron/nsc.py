# nsc.py: register-blind score. ns(text) -> normalized lines*1000 + raw lines (0 exact, 999999 no compile); nl(text) lines
import sys; sys.path.insert(0,'build/heron'); import fastr,re
def _r(x):
  try: return str(fastr.run(x,True)).split('\n')
  except Exception as e: return ['error']
def nl(x): return [l for l in _r(x) if l.startswith('*')]
def ns(x):
  r=_r(x)
  if any('1/1 match' in l for l in r): return 0
  raw=[l for l in r if l.startswith('RAW')]
  if not raw: return 999999
  return sum(l.startswith('*') for l in r)*1000+int(raw[0][4:])
if __name__=='__main__':
  for a in sys.argv[1:]:
    t=open('build/heron/uk/%s.cpp'%a).read(); print(a,ns(t)); print('\n'.join(x[:90] for x in nl(t)[:70]))
