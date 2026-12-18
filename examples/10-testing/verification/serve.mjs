import http from "node:http";
import {readFile} from "node:fs/promises";
import {resolve} from "node:path";
const root=resolve(process.env.LAB_APP || "../candidate");
const allowed={"/":"index.html","/app.mjs":"app.mjs","/model.mjs":"model.mjs","/fixtures.mjs":"fixtures.mjs","/styles.css":"styles.css"};
http.createServer(async(req,res)=>{
 const file=Object.hasOwn(allowed,req.url)?allowed[req.url]:null;
 if(!file){res.writeHead(404).end();return;}
 try{const data=await readFile(resolve(root,file));res.writeHead(200,{"Content-Type":file.endsWith(".mjs")?"text/javascript":file.endsWith(".css")?"text/css":"text/html"}).end(data);}
 catch{res.writeHead(404).end();}
}).listen(8766,"127.0.0.1");
