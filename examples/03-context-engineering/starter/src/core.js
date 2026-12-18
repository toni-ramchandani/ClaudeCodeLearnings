export function matchingCharacters(expected, actual) {
  const typed = Array.from(actual);
  return Array.from(expected).reduce((sum, char, i) => sum + Number(char === typed[i]), 0);
}
export function nextIndex(index, size) {
  return (index + 1) % size;
}
