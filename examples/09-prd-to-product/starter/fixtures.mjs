const checks = ["unit","integration","smoke","uat"].map(check=>({check,revision:"demo-r2",status:"PASS"}));
export const scenarios = {
  eligible:{revision:"demo-r2",evidence:checks},
  stale:{revision:"demo-r2",evidence:checks.map(x=>x.check==="uat"?{...x,revision:"demo-r1"}:x)},
  missing:{revision:"demo-r2",evidence:checks.filter(x=>x.check!=="uat")},
  failed:{revision:"demo-r2",evidence:checks.map(x=>x.check==="smoke"?{...x,status:"FAIL"}:x)},
  unavailable:{revision:"demo-r2",evidence:null},
  loading:{revision:"demo-r2",loading:true}
};
