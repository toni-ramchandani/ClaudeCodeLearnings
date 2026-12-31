import { scenarios } from "./fixtures.mjs";
import { releaseCard } from "./model.mjs";

const selector = document.querySelector("#scenario");
const output = document.querySelector("#card");

function append(tag, text, parent = output) {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}

function render() {
  const card = releaseCard(scenarios[selector.value]);
  output.replaceChildren();
  append("h2", "Candidate: " + card.revision);
  const status = append("p", "Eligibility: " + card.eligibility);
  status.setAttribute("role", "status");
  status.dataset.state = card.eligibility;
  const checks = append("ul", "");
  for (const row of card.checks) {
    const revision = row.revision ? " (" + row.revision + ")" : "";
    append("li", row.check + ": " + row.status + revision, checks);
  }
  if (card.reasons.length) {
    append("h3", "Reasons");
    const reasons = append("ul", "");
    for (const reason of card.reasons) append("li", reason, reasons);
  }
}

selector.addEventListener("change", render);
render();
