import {scenarios} from "./fixtures.mjs";
import {releaseCard} from "./model.mjs";
const selector=document.querySelector("#scenario");
function render(){
  const card=releaseCard(scenarios[selector.value]);
  const root=document.querySelector("#card");
  root.replaceChildren();
  function add(tag,text,parent=root){
    const el=document.createElement(tag); el.textContent=text; parent.append(el); return el;
  }
  add("h2","Candidate: "+card.revision);
  add("p","Eligibility: "+card.eligibility).setAttribute("role","status");
  const list=add("ul","");
  for(const check of card.checks) add("li",check.check+": "+check.status+(check.revision?" ("+check.revision+")":""),list);
  add("h3","Reasons");
  const reasons=add("ul","");
  for(const reason of card.reasons) add("li",reason,reasons);
}
selector.addEventListener("change",render);
render();
