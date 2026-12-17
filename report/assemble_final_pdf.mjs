import fs from 'node:fs';
import path from 'node:path';
import { PDFDocument, rgb } from '../frontend/node_modules/pdf-lib/cjs/index.js';
const root=process.cwd();
const dir=path.join(root,'report/rendered-hq');
const out=path.join(root,'report/AI_Meets_Aqua_STQA_Activity_Report.pdf');
const pdf=await PDFDocument.create();
const W=595.28,H=841.89;
for(let i=1;i<=15;i++){
 const p=path.join(dir,`page-${String(i).padStart(2,'0')}.png`);
 const img=await pdf.embedPng(fs.readFileSync(p));
 const page=pdf.addPage([W,H]);
 const scale=Math.min(W/img.width,H/img.height);
 const iw=img.width*scale, ih=img.height*scale;
 page.drawImage(img,{x:(W-iw)/2,y:(H-ih)/2,width:iw,height:ih});
 page.drawRectangle({x:13,y:13,width:W-26,height:H-26,borderColor:rgb(.35,.35,.35),borderWidth:.65});
}
// Final appendix: faculty interaction photograph retained in the report evidence folder.
const page=pdf.addPage([W,H]);
page.drawText('APPENDIX E',{x:48,y:H-68,size:10,color:rgb(.04,.48,.51)});
page.drawText('Faculty Interaction',{x:48,y:H-100,size:21,color:rgb(.07,.20,.28)});
page.drawText('Photograph recorded during the project discussion at Atria Institute of Technology.',{x:48,y:H-122,size:9,color:rgb(.25,.31,.35)});
const photo=await pdf.embedJpg(fs.readFileSync(path.join(root,'report/evidence/faculty-presentation.jpg')));
const maxW=470,maxH=350,sc=Math.min(maxW/photo.width,maxH/photo.height);
page.drawImage(photo,{x:(W-photo.width*sc)/2,y:H-180-photo.height*sc,width:photo.width*sc,height:photo.height*sc});
page.drawText('Figure E1. Faculty interaction during the AI Meets Aqua project review.',{x:65,y:H-200-photo.height*sc,size:8,color:rgb(.38,.45,.49)});
page.drawText('C Yogeetha  |  1AT24CS045  |  Atria Institute of Technology',{x:110,y:28,size:8,color:rgb(.38,.45,.49)});
page.drawRectangle({x:13,y:13,width:W-26,height:H-26,borderColor:rgb(.35,.35,.35),borderWidth:.65});
const bytes=await pdf.save(); fs.writeFileSync(out,bytes);
console.log(JSON.stringify({out,pages:pdf.getPageCount(),bytes:bytes.length}));
