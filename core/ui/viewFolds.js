import { reactive } from 'vue'

import { load, save } from './local.js'
import { within } from './viewTree.js'

// which folders of the views are folded — remembered by this browser, the same ones in the side panel of /table and in
// the library (T460 §6, T497); a folder renamed or moved keeps its state
const KEY = 'table-side-folded'
const read = () => { try { return JSON.parse(load(KEY) || '[]') } catch { return [] } }
const state = reactive({ list: read() })
function keep(list) {
  state.list = [...new Set(list)]
  save(KEY, JSON.stringify(state.list))
}

export const isFolded = (path) => state.list.includes(path)
export const fold = (path, on) => keep(on ? [...state.list, path] : state.list.filter((x) => x !== path))
export const foldAll = (paths, on) => keep(on ? [...state.list, ...paths] : state.list.filter((x) => !paths.includes(x)))
// `old` became `now`, with all inside it
export const refold = (old, now) => keep(state.list.map((x) => (within(x, old) ? now + x.slice(old.length) : x)))
