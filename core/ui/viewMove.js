import { fold } from './viewFolds.js'
import { liveViews, saveView, setFolders, store } from './viewStore.js'
import { chain, parentOf, stepped, tree, under } from './viewTree.js'

// a view's place among the folders and the folders' own places, changed by a click (T497) — dragging does the same in the
// library, but nothing here needs it
export const folderTree = () => tree(liveViews(), store.data.prefs.folders)  // every folder, an empty one too

// '' — out of the folders; the folders over its new place open, so it is seen there
export async function moveView(slug, folder) {
  const v = await saveView(slug, { folder })
  chain(v.folder).forEach((p) => fold(p, false))
  return v
}
export async function addFolder(path) {
  await setFolders({ folders: [...store.data.prefs.folders, path] })
  chain(parentOf(path)).forEach((p) => fold(p, false))
}
// a folder with all in it under another path: renamed, or put into another folder
async function repath(old, now) {
  chain(parentOf(now)).forEach((p) => fold(p, false))  // where it goes is open: it is seen there
  await setFolders({ rename: [old, now] })
  return now
}
export const moveFolder = (path, into) => repath(path, under(path, into))
// one step up or down among the folders beside it; false — it stands at the edge
export async function stepFolder(path, by) {
  const order = stepped(folderTree().folders, path, by)
  if (order) await setFolders({ folders: order })
  return !!order
}
