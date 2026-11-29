export function availableDay(now = new Date(), preview = false) {
  if (preview || now >= new Date(2027, 0, 1)) return 31;
  if (now < new Date(2026, 11, 1)) return 0;
  return now.getDate();
}
export function daysUntilNewYear(now = new Date()) {
  const year = now.getFullYear() < 2027 ? 2027 : now.getFullYear() + 1;
  // Calendar days, unaffected by DST or the current hour.
  return Math.max(0, Math.round((Date.UTC(year, 0, 1) - Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())) / 86400000));
}
export function readProgress(storage, key) {
  try { const value = JSON.parse(storage.getItem(key)); return new Set(Array.isArray(value) ? value.filter(d => Number.isInteger(d) && d >= 1 && d <= 31) : []); }
  catch { return new Set(); }
}
