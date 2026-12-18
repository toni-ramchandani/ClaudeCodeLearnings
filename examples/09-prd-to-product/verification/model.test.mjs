import {test} from "node:test";
import assert from "node:assert/strict";
import {releaseCard} from "../starter/model.mjs";
import {scenarios} from "../starter/fixtures.mjs";
for(const [name,expected] of Object.entries({eligible:"eligible",stale:"blocked",missing:"blocked",failed:"blocked",unavailable:"unavailable",loading:"loading"})){
 test(name,()=>assert.equal(releaseCard(scenarios[name]).eligibility,expected));
}
test("independent required checks",()=>assert.deepEqual(releaseCard(scenarios.eligible).checks.map(x=>x.check),["unit","integration","smoke","uat"]));
test("stale identity",()=>assert.deepEqual(releaseCard(scenarios.stale).checks[3],{check:"uat",status:"Stale",revision:"demo-r1"}));
test("duplicate",()=>assert.equal(releaseCard({...scenarios.eligible,evidence:[...scenarios.eligible.evidence,scenarios.eligible.evidence[0]]}).eligibility,"blocked"));
test("unexpected",()=>assert.equal(releaseCard({...scenarios.eligible,evidence:[...scenarios.eligible.evidence,{check:"other"}]}).eligibility,"blocked"));
test("malformed",()=>assert.equal(releaseCard({...scenarios.eligible,evidence:[null]}).eligibility,"blocked"));
