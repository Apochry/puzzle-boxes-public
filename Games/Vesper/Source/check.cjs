const {chromium}=require("playwright-core")
const url=require("url").pathToFileURL(__dirname+(process.argv[2]==='portrait.js'?'/Preview.html':'/Vesper.html')).href
;(async()=>{
let browser=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader','--allow-file-access-from-files']})
try{
let page=await browser.newPage({hasTouch:process.env.TOUCH==='yes',viewport:{width:+process.env.WIDTH||1440,height:+process.env.HEIGHT||900}})
page.on('console',m=>console.log(m.text().slice(0,2600)))
page.on('pageerror',e=>console.log('ERROR',e))
await page.goto(url)
await page.waitForFunction(()=>!!window.test,null,{timeout:45000})
let shot=async name=>{await page.screenshot({path:name+'.jpg',quality:92})}
await eval('(async()=>{'+require("fs").readFileSync(process.argv[2]||"route.js","utf8")+'})()')
}finally{await browser.close()}
})()

