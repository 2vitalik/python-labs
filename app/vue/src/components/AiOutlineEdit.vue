<script setup>
import { computed, nextTick, ref } from 'vue'

import EditMark from '@core/components/EditMark.vue'
import GrowArea from '@core/components/GrowArea.vue'
import { ai } from '../ai.js'
import { caretAt } from '../aiOutline.js'
import AiOutlineText from './AiOutlineText.vue'

// the outline of step 1 (T392, T400), edited the way the game's description is: it reads as the outline, a click turns it
// into its Markdown in place — the same type, the caret by the words clicked; leaving the field keeps the change, Esc
// drops what this visit typed, ⌘/Ctrl+Enter leaves. A way back, always, one step each way: the helper's version and the
// student's. `edited` — the student's version (null — the helper's `base`), `mine` — the student's one put aside by
// «повернути»; the count against the second step's ceiling shows only near it
const props = defineProps({ base: String, marks: Array, lit: String, size: Number, busy: Boolean })
const edited = defineModel({ type: String, default: null })
const mine = defineModel('mine', { type: String, default: null })
const emit = defineEmits(['lit'])
const open = ref(false)
const area = ref()
let was = null  // `edited` as this visit found it
let drop = false  // Esc: the visit is undone as the field closes — a model set here reads its old value till the parent draws
const text = computed({ get: () => edited.value ?? props.base, set: (v) => (edited.value = v) })
const near = computed(() => props.size > 0.8 * ai.outline_chars)

async function write(e) {
  if (open.value || props.busy || e.target.closest('a')) return
  const at = e.clientX ? caretAt(e, text.value) : text.value.length
  was = edited.value
  open.value = true
  await nextTick()
  area.value.$el.focus({ preventScroll: true })  // the place clicked is in sight; a tall field would scroll to its end
  area.value.$el.setSelectionRange(at, at)
}
function leave() {
  if (!open.value) return
  open.value = false
  const v = (drop ? was ?? props.base : text.value).trim()
  drop = false
  if (v !== (was ?? props.base).trim()) mine.value = null
  edited.value = v === props.base.trim() ? null : v
}
function key(e) {
  if (e.key === 'Escape') {
    e.stopPropagation()  // a panel around stays open
    drop = true
    e.target.blur()
  } else if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) e.target.blur()
}
const back = () => { mine.value = edited.value; edited.value = null }
const again = () => { edited.value = mine.value; mine.value = null }
</script>

<template>
  <div class="obox edit-host" :class="{ open }" @click="write">
    <GrowArea v-if="open" ref="area" v-model="text" class="src" :readonly="busy" spellcheck="false" @blur="leave" @keydown="key" />
    <div v-else class="shown" :class="{ busy }" role="button" tabindex="0" @keydown.enter.self.prevent="write">
      <AiOutlineText :text :marks :lit @lit="(k) => emit('lit', k)" />
    </div>
    <EditMark v-if="!open && !busy" word="клік — виправити" />
  </div>
  <div v-if="near || (!open && (edited !== null || mine !== null))" class="foot small text-secondary">
    <span v-if="!open && edited !== null">ти змінив конспект ·
      <button type="button" class="link" :disabled="busy" @click="back">повернути, як написав помічник</button></span>
    <span v-else-if="!open && mine !== null">повернуто ·
      <button type="button" class="link" :disabled="busy" @click="again">повернути мою правку</button></span>
    <span v-if="near" class="ms-auto" :class="{ 'text-danger': size > ai.outline_chars }">{{ size }} / {{ ai.outline_chars }} знаків</span>
  </div>
</template>

<style scoped>
/* the frame is there at rest, unseen: the text does not move when it turns into the field */
.obox { position: relative; padding: .35rem .5rem; border: 1px solid var(--bs-border-color-translucent); border-radius: .4rem; }
.obox:not(.open) { cursor: text; }
.obox:not(.open):hover { border-color: var(--bs-border-color); }
.obox.open { border-color: var(--bs-primary-border-subtle); }
.shown.busy { opacity: .7; }
.obox:has(.shown.busy) { cursor: default; }
/* the outline's own type, size and line: only the marks of Markdown appear; the text starts where the outline's does */
.src { display: block; width: 100%; padding: 0 0 0 calc(.45rem + 4px); border: 0; outline: 0; background: none; color: inherit;
       font: inherit; font-size: .86rem; line-height: 1.5; }
.foot { display: flex; flex-wrap: wrap; gap: .25rem 1rem; }
.link { padding: 0; border: 0; background: none; color: var(--bs-link-color); font-size: inherit; }
.link:hover { text-decoration: underline; }
.link:disabled { opacity: .5; text-decoration: none; }
</style>
