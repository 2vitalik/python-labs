// what a column of /table adds up to, no more than MOST lines of it (T510 §5): a column of many answers would grow the line of
// totals and a group's row a dozen lines tall. Those the filter keeps (`on`) and the biggest stay, in their own order; the
// last line is then «+N» — how many are left out
export const MOST = 4
export function few(list) {
  if (list.length <= MOST) return list
  const keep = new Set([...list].sort((a, b) => !!b.on - !!a.on || b.n - a.n).slice(0, MOST - 1))
  return list.filter((f) => keep.has(f))
}
