// Flags text that runs out of its page or into the page number in a brochure.
//   node tests/check-brochure-overflow.js <brochure.html> [more.html ...]
// Opens the file in Chromium on a wide screen, steps through every spread and checks each open page.
const {chromium}=require(process.env.PW_PATH||'playwright');
(async()=>{
  const browser=await chromium.launch(); let total=0;
  for(const file of process.argv.slice(2)){
    const page=await (await browser.newContext({viewport:{width:1500,height:900}})).newPage();
    await page.goto('file://'+require('path').resolve(file)); await page.waitForTimeout(1500);
    await page.evaluate(()=>document.documentElement.style.setProperty('--turn','0.01s'));
    const issues=[];
    for(let i=0;i<40;i++){
      await page.waitForTimeout(220);
      const found=await page.evaluate(()=>{
        const leaves=[...document.querySelectorAll('.leaf')], out=[];
        const right=leaves.find(l=>!l.classList.contains('flipped')), left=[...leaves].reverse().find(l=>l.classList.contains('flipped'));
        const faces=[left&&left.querySelector('.face.back'), right&&right.querySelector('.face.front')].filter(Boolean);
        for(const f of faces){
          const F=f.getBoundingClientRect(), page=f.querySelector('.pg'); if(!page) continue;
          const pageNo=document.getElementById('count').textContent;
          const folio=f.querySelector('.folio'), FR=folio&&folio.getBoundingClientRect();
          for(const el of f.querySelectorAll('h1,h2,h3,p,li,td,th,dt,dd,figcaption,.ttl,.lbl,.c-big,.btn,.vplay,.vlink,.vdur,.more,.c-src,b,span')){
            if(el.closest('.folio')||el.closest('.img')) continue;
            if(!el.textContent.trim()||el.children.length&&el.tagName!=='LI'&&el.tagName!=='P'&&el.tagName!=='TD') continue;
            const r=el.getBoundingClientRect(); if(!r.width||!r.height) continue;
            let why='';
            if(r.bottom>F.bottom+1||r.right>F.right+1||r.left<F.left-1||r.top<F.top-1) why='outside the page';
            else if(FR&&r.bottom>FR.top+1&&r.top<FR.bottom&&r.right>FR.left&&r.left<FR.right&&!el.closest('.viewing')) why='over the page number';
            else if(el.scrollWidth>el.clientWidth+2&&getComputedStyle(el).overflow!=='visible') why='clipped sideways';
            if(why) out.push({spread:pageNo,why,text:el.textContent.trim().slice(0,70)});
          }
          const card=f.querySelector('.card'); if(card){const c=card.getBoundingClientRect(); if(c.bottom>F.bottom||c.right>F.right) out.push({spread:pageNo,why:'card outside the page',text:card.textContent.trim().slice(0,50)})}
        }
        return out;
      });
      issues.push(...found);
      const more=await page.evaluate(()=>!document.getElementById('next').disabled);
      if(!more) break; await page.click('#next');
    }
    const seen=new Set(), uniq=issues.filter(x=>{const k=x.spread+x.why+x.text; if(seen.has(k)) return false; seen.add(k); return true});
    console.log(file,uniq.length?uniq.length+' issues':'ok'); uniq.forEach(x=>console.log('  ',x.spread,'|',x.why,'|',x.text));
    total+=uniq.length; await page.close();
  }
  await browser.close(); process.exit(total?1:0);
})();
