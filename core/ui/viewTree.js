// the views as a tree of folders (T460 §6), with no Vue in it: a folder inside a folder is told by its path in `folder` —
// «Кінець семестру / Лаба 3». The side panel of /table, the library and a new view's folder field stand on it
export const SEP = ' / '
const low = (s) => String(s ?? '').toLocaleLowerCase('uk')

// the path and the paths over it: 'a / b' → ['a', 'a / b']
export const chain = (path) => (path ? path.split(SEP).map((_, i, all) => all.slice(0, i + 1).join(SEP)) : [])
// a folder's path once its own name is `name`: the folders over it stay
export function renamed(path, name) {
  const up = path.lastIndexOf(SEP)
  return up < 0 ? name : path.slice(0, up + SEP.length) + name
}
// a path as typed: «a/b», «a /  b» → «a / b»; one of the `known` stays as it is (its name may hold a bare «/»)
export function pathOf(text, known = []) {
  const s = String(text || '').replace(/\s+/g, ' ').trim()
  return known.includes(s) ? s : s.split('/').map((x) => x.trim()).filter(Boolean).join(SEP)
}

// { root, folders }: `root` — the views in no folder; `folders` — nodes { name, path, kids, views }. A folder stands where
// `folders` lists it; one not listed — where its first listed folder inside stands, else after the listed, as it comes.
// A parent is there even when only the folders inside it hold views
export function tree(views, folders = []) {
  const rank = new Map()
  folders.forEach((f, i) => f && !rank.has(f) && rank.set(f, i))
  const nodes = new Map()
  const top = []
  function node(path) {
    if (!nodes.has(path)) {
      const up = path.lastIndexOf(SEP)
      const n = { name: path.slice(up < 0 ? 0 : up + SEP.length), path, kids: [], views: [] }
      nodes.set(path, n)
      ;(up < 0 ? top : node(path.slice(0, up)).kids).push(n)
    }
    return nodes.get(path)
  }
  for (const f of rank.keys()) node(f)
  const root = []
  for (const v of views) (v.folder ? node(v.folder).views : root).push(v)
  const first = (n) => (rank.has(n.path) ? rank.get(n.path) : Math.min(Infinity, ...n.kids.map(first)))
  function order(list) {
    const r = new Map(list.map((n) => [n, first(n)]))
    list.sort((a, b) => (r.get(a) === r.get(b) ? 0 : r.get(a) - r.get(b)))
    list.forEach((n) => order(n.kids))
  }
  order(top)
  return { root, folders: top }
}
// every folder's path, a parent before what is inside it
export const paths = (folders) => folders.flatMap((f) => [f.path, ...paths(f.kids)])
// how many views a folder holds, with the folders inside it: { path: n }
export function counts(views) {
  const n = {}
  for (const v of views) for (const p of chain(v.folder)) n[p] = (n[p] || 0) + 1
  return n
}

// a view found by a word — in its name, «для чого», tags, folder — and by a tag, if one is picked
export function hit(v, q = '', tag = '') {
  const w = low(q.trim())
  return (!tag || (v.tags || []).includes(tag)) && (!w || [v.title, v.about, v.folder, ...(v.tags || [])].some((s) => low(s).includes(w)))
}
// the tags of the views with how many views wear each, by the alphabet: [{ tag, n }]
export function tagsOf(views) {
  const n = {}
  for (const v of views) for (const t of new Set(v.tags || [])) n[t] = (n[t] || 0) + 1
  return Object.keys(n).sort((a, b) => a.localeCompare(b, 'uk')).map((tag) => ({ tag, n: n[tag] }))
}
