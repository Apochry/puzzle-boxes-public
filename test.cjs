const {execFileSync} = require('node:child_process')
const path = require('node:path')
for (const {name} of require('./Website/src/games.json')) {
  const cwd = path.join(__dirname,'Games',name,'Source')
  const checks = ['Rime','Ember'].includes(name) ? ['test.mjs','verify.mjs'] : name==='Vesper' ? ['verify.mjs','audit.mjs'] : ['verify.mjs']
  for (let file of checks) execFileSync(process.execPath,[file],{cwd,stdio:'pipe'})
  console.log(name+' passed')
}
