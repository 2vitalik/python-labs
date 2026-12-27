import { reactive } from 'vue'

import * as api from './api.js'
import { load as recall } from './local.js'
import { dropLocal, localDrafts } from './viewDrafts.js'
import { refold } from './viewFolds.js'

// what /table and its library of views share (T315 §7–§8): the table's payload — rows, columns' sources, views, the teacher's
// prefs — read once; every change of a view goes to the API and its answer comes back into the list. `drafts` — by view,
// the person's last step where its look is not the saved one; `recent` — their latest looks over all views (T460 §5);
// `last` — the view they have open, or had last on this page
export const store = reactive({ data: null, error: '', versions: null, drafts: {}, recent: [], last: '' })
export const DRAFTS = 'Чернетки'  // the folder new views and copies fall into when their source has none (T460 §6)
export const TESTS = 'table-test'  // remembered by the browser: '1' — the invented students stand among the rows (T470 §5)

export async function load() {
  try {
    const [data, mine, shelf] = await Promise.all([api.getTable(recall(TESTS) === '1'), api.getMySteps().catch(() => ({ drafts: {}, recent: [] })),
                                             api.getBricks().catch(() => ({ bricks: [] }))])
    Object.assign(store, { drafts: mine.drafts, recent: mine.recent, data: { ...data, bricks: shelf.bricks }, error: '' })  // the bricks its views name (T474)
    handOver()
  } catch (e) {
    store.error = e.message
  }
}
// a draft this browser kept from before the steps becomes the person's step on its view; one that could not be written waits
async function handOver() {
  for (const [slug, query] of Object.entries(localDrafts())) {
    try {
      if (viewOf(slug) && !store.drafts[slug]) store.drafts[slug] = await api.postViewStep(slug, { query, kind: 'start', text: 'чернетка з цього браузера' })
      dropLocal(slug)
    } catch { /* next time */ }
  }
}
export const viewOf = (slug) => store.data?.views.find((v) => v.slug === slug)
export const liveViews = () => (store.data?.views || []).filter((v) => !v.archived_at)
// what a bare /table opens: the view this person had open last — on this page, else as the server remembers it — else the first tab
export function homeView() {
  const live = liveViews()
  const at = (slug) => live.find((v) => v.slug === slug)
  return at(store.last) || at(store.data?.last) || live.filter((v) => v.pinned).sort((a, b) => a.order - b.order)[0] || live[0]
}
function put(v) {
  const i = store.data.views.findIndex((x) => x.slug === v.slug)
  if (i < 0) store.data.views.push(v)
  else store.data.views[i] = v
  if (v.folder && !store.data.prefs.folders.includes(v.folder)) store.data.prefs.folders.push(v.folder)
  store.versions = null  // a save may have added one
  return v
}

export const createView = async (body) => put(await api.postTableView(body))
// a copy of a view as it is saved: it remembers what it was made from and stands right after it — in its folder, or in
// «Чернетки»; it is not put on the tabs by itself
export async function copyView(v) {
  const c = await createView({ title: `${v.title} (копія)`, emoji: v.emoji, about: v.about, query: v.query, folder: v.folder || DRAFTS, tags: v.tags,
                               pinned: false, parent: v.slug, parent_version: v.version })
  const order = liveViews().map((x) => x.slug).filter((s) => s !== c.slug)
  order.splice(order.indexOf(v.slug) + 1, 0, c.slug)
  await orderViews(order)
  return c
}
export const saveView = async (slug, patch) => put(await api.putTableView(slug, patch))
export const archiveView = async (slug, on = true) => put(await api.archiveTableView(slug, on))
export async function removeView(slug) {
  await api.deleteTableView(slug)
  store.data.views = store.data.views.filter((v) => v.slug !== slug)
  store.versions = null
  delete store.drafts[slug]
}
// the order of the tabs and of the library: the slugs given go first, in that order
export async function orderViews(slugs) {
  slugs.forEach((s, i) => (viewOf(s).order = i))
  store.data.views.sort((a, b) => a.order - b.order)
  store.data.views = (await api.orderTableViews(slugs)).views
}
// { folders: [...] } — their order; { rename: [old, new] } — a folder renamed with its views («» dissolves it)
export async function setFolders(body) {
  const r = await api.postViewFolders(body)
  if (body.rename?.[1]) refold(...body.rename)  // folded, it stays so under its new name — before the list is drawn again
  store.data.prefs.folders = r.folders
  store.data.views = r.views
}
export const setQuiet = async (quiet) => (store.data.prefs = await api.putTablePrefs({ quiet }))

export async function loadVersions() {
  store.versions = (await api.getViewVersions()).versions
}
export const versionsOf = (slug) => (store.versions || []).filter((v) => v.view === slug)
export async function editVersion(slug, n, patch) {
  const v = await api.putViewVersion(slug, n, patch)
  const i = (store.versions || []).findIndex((x) => x.view === slug && x.n === n)
  if (i >= 0) store.versions[i] = v
  return v
}
export const restoreVersion = async (slug, n) => put(await api.restoreViewVersion(slug, n))
