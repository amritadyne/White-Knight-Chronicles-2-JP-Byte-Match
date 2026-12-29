import re,sys
def m(f): return {l.split()[0] if re.match('[0-9a-f]{8}',l) else re.search(r'\b[0-9a-f]{8}\b',l).group() for l in open(f) if 'MATCH' in l and re.search(r'\b[0-9a-f]{8}\b',l)}
a,b=m('build/check_base.log'),m('build/check.log')
print(len(a),len(b),'lost',sorted(a-b),'new',len(b-a))
