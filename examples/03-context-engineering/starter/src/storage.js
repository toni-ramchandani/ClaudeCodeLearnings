export function loadIndex(read, size) {
  try {
    const raw = read();
    if (typeof raw !== 'string' || !/^(0|[1-9][0-9]*)$/.test(raw)) return 0;
    const index = Number(raw);
    return Number.isSafeInteger(index) && index < size ? index : 0;
  } catch { return 0; }
}
export function saveIndex(write, index) {
  try { write(String(index)); return true; } catch { return false; }
}
