import { matchingCharacters, nextIndex } from './core.js';
import { loadIndex, saveIndex } from './storage.js';

const passages = ['Practice makes progress.', 'Small steps build skill.', 'Accuracy before speed.'];
const key = 'typingLive.passage.v1';
let index = loadIndex(() => localStorage.getItem(key), passages.length);
const target = document.getElementById('target');
const position = document.getElementById('position');
const entry = document.getElementById('entry');
const count = document.getElementById('count');
function render() { count.textContent = matchingCharacters(passages[index], entry.value); }
function showPassage() {
  target.textContent = passages[index];
  position.textContent = `Passage ${index + 1} of ${passages.length}`;
  entry.value = '';
  render();
}
entry.addEventListener('input', render);
document.getElementById('reset').addEventListener('click', () => { entry.value = ''; render(); entry.focus(); });
document.getElementById('next').addEventListener('click', () => {
  index = nextIndex(index, passages.length);
  saveIndex(value => localStorage.setItem(key, value), index);
  showPassage();
  entry.focus();
});
showPassage();
