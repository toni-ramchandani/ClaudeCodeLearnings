import {mkdtempSync,cpSync,copyFileSync,readFileSync,writeFileSync,rmSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {spawnSync} from "node:child_process";
const lab=fileURLToPath(new URL("../",import.meta.url));
const prior=fileURLToPath(new URL("../../09-prd-to-product/",import.meta.url));
const tmp=mkdtempSync(join(tmpdir(),"release-tdd-"));
try{
 cpSync(join(prior,"starter"),join(tmp,"starter"),{recursive:true});
 cpSync(join(prior,"verification"),join(tmp,"verification"),{recursive:true});
 const target=join(tmp,"starter","model.mjs");
 const test=()=>spawnSync(process.execPath,["--test","--test-reporter=tap",join(tmp,"verification","model.test.mjs")],{encoding:"utf8",timeout:30000});
 function verify(expected,marker){const r=test();console.log(r.stdout,r.stderr);if(r.status!==expected||!r.stdout.includes(marker))throw Error("unexpected result");}
 copyFileSync(join(lab,"starter","model.mjs"),target);
 verify(1,"not ok 2 - stale");
 copyFileSync(join(prior,"starter","model.mjs"),target);
 verify(0,"# pass 11");
 const fixed=readFileSync(target,"utf8");
 writeFileSync(target,fixed.replace('"unit","integration","smoke","uat"','"unit","integration","smoke"'));
 verify(1,"not ok");
 writeFileSync(target,fixed.replace('reasons.length?"blocked":"eligible"','"blocked"'));
 verify(1,"not ok 1 - eligible");
}finally{rmSync(tmp,{recursive:true,force:true});}
