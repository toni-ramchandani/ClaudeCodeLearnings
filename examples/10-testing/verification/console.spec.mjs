import {test,expect} from "@playwright/test";
test.beforeEach(async({page})=>{
 await page.route("**/*",route=>new URL(route.request().url()).origin==="http://127.0.0.1:8766"?route.continue():route.abort());
 await page.goto("/");
});
for(const [scenario,status,reason] of [
 ["eligible","eligible",null],["stale","blocked","uat: Stale (demo-r1)"],["missing","blocked","uat: Missing"],["failed","blocked","smoke: Nonpassing"],["unavailable","unavailable","Evidence unavailable"],["loading","loading","Evidence loading"]
]){
 test(scenario,async({page})=>{
  await page.getByLabel("Evidence scenario").selectOption(scenario);
  await expect(page.getByRole("heading",{name:"Candidate: demo-r2"})).toBeVisible();
  await expect(page.getByRole("status")).toHaveText("Eligibility: "+status);
  for(const name of ["unit","integration","smoke","uat"]) await expect(page.getByRole("listitem").filter({hasText:new RegExp("^"+name+":")}).first()).toBeVisible();
  if(reason) await expect(page.getByRole("listitem").filter({hasText:reason}).first()).toBeVisible();
  await expect(page.getByRole("button",{name:/approve|deploy|release/i})).toHaveCount(0);
 });
}
test("transition and narrow viewport",async({page})=>{
 await page.setViewportSize({width:320,height:800});
 const select=page.getByLabel("Evidence scenario");
 await select.focus(); await expect(select).toBeFocused();
 await select.press("End"); await expect(page.getByRole("status")).toHaveText("Eligibility: loading");
 await select.selectOption("stale"); await expect(page.getByRole("status")).toHaveText("Eligibility: blocked");
 await select.selectOption("eligible"); await expect(page.getByRole("status")).toHaveText("Eligibility: eligible");
 await expect(page.getByText("demo-r1",{exact:false})).toHaveCount(0);
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
});
