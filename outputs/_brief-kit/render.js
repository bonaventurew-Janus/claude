const {chromium}=require('playwright');const fs=require('fs');
const [,,inp,out,hdr]=process.argv;const HDR=hdr||'DAILY MEETING BRIEF · CONFIDENTIAL';
const logo=fs.readFileSync(require('path').join(__dirname,'logo.svg'),'utf8').replace('height="30"','height="22"');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+require('path').resolve(inp));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:require('path').resolve(out),format:'A4',printBackground:true,displayHeaderFooter:true,
headerTemplate:`<div style="width:100%;margin:0 16mm;padding-bottom:5px;border-bottom:1.5px solid #F29F05;display:flex;justify-content:space-between;align-items:flex-end;font-family:Poppins;font-size:7px;letter-spacing:1.4px;color:#5b6370">${logo}<span>${HDR}</span></div>`,
footerTemplate:`<div style="width:100%;margin:0 16mm;display:flex;justify-content:space-between;font-family:Poppins;font-weight:600;font-size:6.5px;letter-spacing:1.2px;color:#0b0d12"><span>© JANUS DIGITAL GLOBAL FZE, 2026</span><span style="background:#F5B700;border-radius:8px;padding:1px 6px"><span class="pageNumber"></span></span></div>`,
margin:{top:'24mm',bottom:'16mm',left:'16mm',right:'16mm'}});await b.close();})();
