import { onBeforeUnmount, ref, watchEffect } from 'vue'

import { load, save } from './local.js'
import { slim } from './slim.js'

// «лише таблиця» of /table (T510): the page without its head — no crumbs, no name of the view and what it is for; the
// search and the button of the mode stand on the tabs, ↶ ↷ and what waits unsaved — at the end of the setup line.
// This browser remembers it; `F` flips it (tableKeys.js)
const KEY = 'table-focus'
export const focus = ref(load(KEY) === '1')
export function toggleFocus() {
  focus.value = !focus.value
  save(KEY, focus.value ? '1' : '')
}
// the page says it to the shell while it is open
export function useFocus() {
  watchEffect(() => (slim.value = focus.value))
  onBeforeUnmount(() => (slim.value = false))
  return focus
}
