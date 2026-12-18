// Presenter-owned deterministic policy; not an agent implementation target.
const required = ["unit","integration","smoke","uat"];
export function releaseCard(snapshot) {
  const {revision,evidence,loading} = snapshot;
  const checks = required.map(check=>({check,status:"Missing",revision:null}));
  const reasons = [];
  if (loading === true) return {revision,checks,eligibility:"loading",reasons:["Evidence loading"]};
  if (typeof revision !== "string" || !revision.trim() || !Array.isArray(evidence))
    return {revision,checks,eligibility:"unavailable",reasons:["Evidence unavailable"]};
  for (const row of evidence) {
    if (!row || !required.includes(row.check)) reasons.push("Unexpected evidence");
  }
  for (const check of checks) {
    const rows = evidence.filter(row=>row?.check===check.check);
    if (rows.length!==1) {
      check.status=rows.length?"Duplicate":"Missing";
      reasons.push(check.check+": "+check.status);
      continue;
    }
    const row=rows[0];
    check.revision=typeof row.revision==="string"?row.revision:null;
    check.status=row.revision!==revision?"Stale":row.status==="PASS"?"PASS":"Nonpassing";
    if(check.status!=="PASS") reasons.push(check.check+": "+check.status+(check.status==="Stale"?" ("+check.revision+")":""));
  }
  return {revision,checks,eligibility:reasons.length?"blocked":"eligible",reasons};
}
