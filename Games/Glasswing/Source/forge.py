# Glasswing, 1903
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(file):
 exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('foundry')
run('ornament')
run('cabinet')
run('crown')
for name in ['locks','house','apparatus','escapement','kernel','garden']:
 if os.path.exists(name+'.py'):run(name)
run('pour')
