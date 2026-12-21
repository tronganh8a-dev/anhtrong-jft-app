// node giaoan_buoi18_pdf.js <html> <pdf>  (cần playwright)
const {chromium}=require('playwright');
(async()=>{const [h,o]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true,margin:{top:'14mm',bottom:'14mm',left:'13mm',right:'13mm'},displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="font-size:8px;color:#7d93a5;width:100%;text-align:center">Giáo án Cấp tốc Buổi 18 · Anh Trọng Dạy JFT · <span class="pageNumber"></span>/<span class="totalPages"></span></div>'});
await b.close()})();
