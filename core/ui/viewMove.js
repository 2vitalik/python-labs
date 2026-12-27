import { fold } from './viewFolds.js'
import { after, lastIn, swapped } from './viewPlace.js'
import { liveViews, orderViews, saveView, setFolders, store, viewOf } from './viewStore.js'
import { chain, parentOf, paths, renamed, stepped, tree, under } from './viewTree.js'

// a view's place among the folders and the folders' own places, changed by a click (T497) or a key (T514) — dragging does
// the same in the library, but nothing here needs it
export const folderTree = () => tree(liveViews(), store.data.prefs.folders)  // every folder, an empty one too
const unfold = (path) => chain(path).forEach((p) => fold(p, false))

// '' — out of the folders; the folders over its new place open, so it is seen there
export async function moveView(slug, folder) {
  const v = await saveView(slug, { folder })
  unfold(v.folder)
  return v
}
// the same, and last among the views there. The row lands at once; the server hears the folder first, so the answer about
// the order has it
export async function seatView(slug, folder) {
  const order = lastIn(liveViews(), slug, folder)
  unfold(folder)
  viewOf(slug).folder = folder
  if (order) {
    order.forEach((s, i) => (viewOf(s).order = i))
    store.data.views.sort((a, b) => a.order - b.order)
  }
  await saveView(slug, { folder })
  if (order) await orderViews(order)
}
// one step up or down among the views of its folder, or nothing at the edge
export async function stepView(slug, by) {
  const order = swapped(liveViews(), slug, by)
  if (order) await orderViews(order)
}
// an empty folder, open; there is one already — it is only brought into sight
export async function addFolder(path) {
  if (paths(folderTree().folders).includes(path)) return unfold(parentOf(path))
  await setFolders({ folders: [...store.data.prefs.folders, path] })
  unfold(path)
}

// every [old, now] of a folder's path changed here, in turn: a key that waited for its turn finds its folder by it (viewSideEdit.js)
export const repaths = []
// a folder with all in it under another path; `folders` — their order, told along
async function repath(old, now, folders) {
  unfold(parentOf(now))  // where it goes is open: it is seen there
  await setFolders({ folders, rename: [old, now] })
  repaths.push([old, now])
  return now
}
export const moveFolder = (path, into) => repath(path, under(path, into))
export const renameFolder = (path, name) => repath(path, renamed(path, name))
// out of the folder that holds it, to stand right after that one
export function outFolder(path) {
  const holder = parentOf(path)
  return repath(path, under(path, parentOf(holder)), after(paths(folderTree().folders), path, holder))
}
// the folder goes, its views go one level up
export const dropFolder = (path) => setFolders({ rename: [path, ''] })
// one step up or down among the folders beside it; false — it stands at the edge
export async function stepFolder(path, by) {
  const order = stepped(folderTree().folders, path, by)
  if (order) await setFolders({ folders: order })
  return !!order
}
