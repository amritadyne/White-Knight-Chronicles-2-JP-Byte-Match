import sys,difflib; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import regress
regress.init()
for s in sys.argv[1:]:
    _,r=regress.one(int(s,16)); print('==',s)
    if r: print('\n'.join(l[:150] for l in difflib.unified_diff((r[0] or '').split('\n'),(r[1] or '').split('\n'),lineterm='',n=1)))
