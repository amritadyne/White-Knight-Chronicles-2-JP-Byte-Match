import sys,re,bat
for a in sys.argv[1:]:
  B=bat.target(a); o=[]
  for x in B:
    m=re.match(r'(stw|sth|stb|lhz|lbz|lwz) r\d+,(\d+)\(r1\)|addi r\d+,(r1),(\d+)$',x)
    if m: o.append(('a'+m.group(4)) if m.group(3) else m.group(1)[0]+m.group(1)[-1]+m.group(2))
  print(' ',a,B[0],' '.join(o))
