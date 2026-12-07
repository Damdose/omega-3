const { chromium } = require('/Users/damientamazout/Documents/crm-heyfuture/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1584,height:396}});
for(const v of ['a','b']){await p.goto('file://'+__dirname+'/'+v+'.html');await p.waitForTimeout(500);
const f=await p.evaluate(()=>document.fonts.check('300 64px Albert'));console.log(v,'police',f);
await p.screenshot({path:__dirname+'/banniere-'+v+'.jpg',type:'jpeg',quality:88});}
await b.close()})();
