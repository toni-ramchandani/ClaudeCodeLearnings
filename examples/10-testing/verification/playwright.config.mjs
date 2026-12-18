import {defineConfig} from "@playwright/test";
export default defineConfig({
 testDir:".",testMatch:"console.spec.mjs",workers:1,retries:0,timeout:15000,
 use:{baseURL:"http://127.0.0.1:8766",browserName:"chromium",trace:"retain-on-failure"},
 webServer:{command:"node serve.mjs",url:"http://127.0.0.1:8766",reuseExistingServer:false,timeout:15000}
});
