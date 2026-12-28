from co21 import *
def ordr(s):
  try: o=[re.sub(r'\s+',' ',x.strip()) for x in O_(s)]
  except Exception: return None
  j=';'.join(o)
  m=re.search(r'mr (r[123]\d),(r[123]\d);(?:li r5,0;)?bl;lwz (r\d+),20\(r\d+\);(cmplw cr7,(r\d+),(r\d+));(\w+)',j)
  if not m: return None
  c,k,z=m.group(1),m.group(2),m.group(3)
  a='zk' if m.group(5)==z else 'kz'
  ex=[('kz' if q[0]==k else 'zk')+q[2] for q in re.findall(r'cmplw cr7,(r\d+),(r\d+);(\w+)',j[m.end():]) if {q[0],q[1]}=={k,z}]
  return a+m.group(7),tuple(ex)
if __name__=='__main__':
  print(ordr('') if 0 else '')
  J=[(m20(a,q,i,e,r=r,o=o),a+q+i+str(e)+r+o) for a in '59xy' for q in 'abcdefg'+'ABCDEFGH' for i in 'r' for e in (0,) for r in '0abcdehijmnopq' for o in ('t',)]
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:(ordr(j[0]),ms(j[0])),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r[0]: d[r].append(j[1])
  for k in sorted(d,key=lambda k:k[1])[:26]: print(k,len(d[k]),d[k][:6])
