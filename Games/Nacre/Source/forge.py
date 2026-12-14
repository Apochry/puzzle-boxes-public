"""NACRE | a moon-driven tide clock. Native Blender builder."""
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(file):
 exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('foundry')
run('ornament')
run('craft')
for file in ['chest','sea','whales','moon','tide','tools','mural','tumbler','ends','isles','nocturne','jack','sight','refine','mounts','interior']:
 if os.path.exists(file+'.py'):run(file)
run('pour')
