import {scenarios} from "./fixtures.mjs";
import {releaseCard} from "./model.mjs";
const selector=document.querySelector("#scenario");
function render(){
  const card=releaseCard(scenarios[selector.value]);
  // TODO: implement ReleaseCard presentation according to PRD and DESIGN.
  document.querySelector("#card").textContent=card.revision;
}
selector.addEventListener("change",render);
render();
