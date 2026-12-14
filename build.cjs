// Shared publisher for the cabinet and the four standalone games.
const fs = require('node:fs')
const path = require('node:path')
const esbuild = require('esbuild')
const {createHash} = require('node:crypto')
const games = require('./Website/src/games.json')
const args = new Set(process.argv.slice(2))
const verify = args.has('--verify')
const offline = args.has('--offline')
const debug = args.has('--test')
if (debug && !offline) throw Error('Use --test only with --offline')
if (offline && verify) throw Error('Verify the web build separately')
process.chdir(__dirname)
const base = 'Website/src/'
const output = 'Website/dist/'
const read = file => fs.readFileSync(file, 'utf8').replaceAll('\r\n', '\n')
const b64 = file => fs.readFileSync(file).toString('base64')
const digest = buf => createHash('sha256').update(buf).digest('hex')
const licenses = ['three','eb-garamond','cinzel'].map(n => read('Licenses/'+n+'.txt')).join('\n')
const fonts = [['cinzel',400],['eb-garamond',400],['eb-garamond',400,'italic']].map(([font,weight,style='normal'])=>{
  const file = require.resolve('@fontsource/'+font+'/files/'+font+'-latin-'+weight+'-'+style+'.woff2')
  return '@font-face{font-family:'+font+';font-weight:'+weight+';font-style:'+style+';src:url(data:font/woff2;base64,'+b64(file)+') format("woff2")}'
}).join('')
let index = read(base+'index.html')
const controls = read(base+'controls.css')
const seen = new Set()
function emit(name, data) {
  seen.add(name)
  if (!verify) return fs.writeFileSync(output+name, data)
  const original = fs.readFileSync(output+name)
  if (digest(data) !== digest(original)) {
    console.error(name+' differs from the stored website.')
    process.exitCode=1
  }
}
if (!offline) {
  if (!verify) fs.mkdirSync(output,{recursive:true})
  for (const asset of fs.readdirSync(base)) {
    if (!['index.html','games.json','controls.css'].includes(asset)) emit(asset, fs.readFileSync(base+asset))
  }
}
for (const game of games) {
  const {name,script,room,model,dawn} = game
  const root = path.resolve('Games',name,'Source')
  const src = f => path.join(root,f)
  const code = esbuild.buildSync({
    absWorkingDir:root,entryPoints:['game.js'],bundle:true,
    define:{DEBUG:String(debug)},minify:true,write:false,
    format:'iife',target:'es2022',legalComments:'inline'
  }).outputFiles[0].text
  const template = read(src('stage.html')).replace('/*fonts*/',()=>fonts).replace('/*controls*/',()=>controls)
  if (offline) {
    const image = f => 'data:image/png;base64,'+b64(src(f))
    const assets = {room:image('room.png'),case:b64(src('case.bin'))}
    if (dawn) assets.dawn = image('dawn.png')
    const html = template.replaceAll('<a class="choose" href="./">Choose a box</a>','').replace('</style>\n<canvas','</style></head><body>\n<canvas')
    const head = '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>'+name+' · Puzzle Boxes</title>\n'
    const body = '<script>const ASSETS='+JSON.stringify(assets)+';\n'+code.replace(/<\/script/gi,'<\\/script')+'</script></body></html>\n<!--\n'+licenses+'\n-->'
    fs.writeFileSync(src(name+'.html'),head+html+body)
    console.log('Built '+name+'.html')
    continue
  }
  emit(room,fs.readFileSync(src('room.png')))
  emit(model,fs.readFileSync(src('case.bin')))
  const assets={room:'./'+room}
  if (dawn) {
    assets.dawn='./'+dawn
    emit(dawn,fs.readFileSync(src('dawn.png')))
  }
  assets.modelURL='./'+model
  // Match the formatting of the published v5 bundles for byte-level verification.
  let spec=JSON.stringify(assets)
  if (['Glasswing','Nacre'].includes(name)) spec=spec.replace(/"(room|modelURL)":/g,'$1:')
  let bundle='const ASSETS='+spec+';\n'+code
  if (['Rime','Ember'].includes(name)) bundle+='\n\n\n/*\n'+licenses+'\n*/'
  else bundle=bundle.replaceAll('\n','\r\n')
  emit(script,bundle)
  const slot='<!-- '+name.toLowerCase()+' -->'
  if (!index.includes(slot)) throw Error('Missing chooser template for '+name)
  index=index.replace(slot,()=>template)
}
if (!offline) {
  emit('index.html',index)
  if (verify) for(const file of fs.readdirSync(output)) if (!seen.has(file))throw Error('Untracked web output '+file)
  if (!process.exitCode) console.log((verify?'Verified ':'Built ')+seen.size+' website files.')
}
