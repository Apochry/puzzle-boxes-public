"""VESPER | Palace of the Sunbird. Native Blender builder."""
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(file):
 exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('foundry')
run('ornament')
run('craft')
for file in ['lapidary','palace','peacock','facade','balconies','balance','spectrum','weave','theatre','gardens','keyboard','court','sun','joinery','tambour']:
 if os.path.exists(file+'.py'):run(file)
run('pour')


