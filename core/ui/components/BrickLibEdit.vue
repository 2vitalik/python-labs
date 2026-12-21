<script setup>
import { nextTick, ref } from 'vue'

// a brick's word changed where it reads (T474), as InlineText does it — a click makes it a field in the same place — with
// the standard pair under the field: Enter or «Зберегти» saves, Esc or «Скасувати» puts it back, leaving it saves too. The
// pair and an error hang over the next row: nothing moves. `list` — the id of a <datalist> to offer; slot `empty` — the
// way in while there is no value
const p = defineProps({ value: { type: String, default: '' }, save: { type: Function, required: true }, list: String, required: Boolean, placeholder: String })
const root = ref()
const field = ref()
const open = ref(false)
const draft = ref('')
const busy = ref(false)
const error = ref('')
const saved = ref(false)

async function edit() {
  if (open.value) return
  draft.value = p.value
  open.value = true
  await nextTick()
  field.value?.focus()
}
function close() {
  open.value = false
  error.value = ''
}
async function commit() {
  const v = draft.value.trim()
  if (busy.value || !open.value) return
  if (v === p.value.trim() || (p.required && !v)) return close()
  busy.value = true
  error.value = ''
  try {
    await p.save(v)
    close()
    saved.value = true
    setTimeout(() => (saved.value = false), 1400)
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
// Tab onto the pair is not leaving; nor is the word at rest giving its focus to the field. No root — the row was unmounted
// with the field open (a new section moves it under another heading) while its save is on the way
const leave = (e) => open.value && root.value && e.target !== root.value && !root.value.contains(e.relatedTarget) && commit()
const esc = (e) => open.value && (e.stopPropagation(), close())
</script>

<template>
  <span ref="root" class="inl can ble" :class="{ open, saved, empty: !value }" :role="open ? null : 'button'" :tabindex="open ? null : 0"
        :title="open ? null : 'Клік — змінити'" @click="edit" @keydown.enter.self.prevent="edit" @keydown.esc="esc" @focusout="leave">
    <template v-if="!open">
      <slot v-if="value">{{ value }}</slot>
      <slot v-else name="empty"><span class="inl-none">{{ placeholder }}</span></slot>
    </template>
    <template v-else>
      <span class="ble-w" :data-v="draft || placeholder || ' '">
        <input ref="field" v-model="draft" size="1" class="ble-f" :class="{ bad: error }" :list :readonly="busy" :placeholder :aria-label="placeholder"
               @keydown.enter.prevent="!$event.isComposing && commit()">
      </span>
      <span class="ble-pop" @mousedown.prevent @click.stop>
        <span class="d-flex gap-1">
          <button type="button" class="btn btn-sm btn-success" :disabled="busy" @click="commit">Зберегти</button>
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="close">Скасувати</button>
        </span>
        <span v-if="error" class="ble-err">{{ error }}</span>
      </span>
    </template>
  </span>
</template>

<style scoped>
/* the field takes the text's place, as InlineText's does: the same type, sized by its own text */
.ble.open { position: relative; min-width: 0; }
.ble-w { display: inline-grid; max-width: calc(100% + .4rem); min-width: 0; margin: 0 -.2rem; vertical-align: top; }
.ble-w::after { content: attr(data-v) ' '; grid-area: 1 / 1; overflow: hidden; padding: 0 .2rem; visibility: hidden; white-space: pre; }
.ble-f { grid-area: 1 / 1; width: 100%; min-width: 8ch; padding: 0 .2rem; border: 0; border-radius: .2rem; outline: 0; background: var(--bs-body-bg);
         color: var(--bs-body-color); font: inherit; box-shadow: 0 0 0 1px var(--bs-primary-border-subtle), 0 0 0 .22rem color-mix(in srgb, var(--bs-primary) 16%, transparent); }
.ble-f.bad { box-shadow: 0 0 0 1px var(--bs-danger), 0 0 0 .22rem color-mix(in srgb, var(--bs-danger) 18%, transparent); }
.ble-f:read-only { opacity: .6; }
.ble-pop { position: absolute; z-index: 35; top: calc(100% + .35rem); left: -.2rem; display: grid; gap: .3rem; width: max-content; max-width: min(22rem, 90vw);
           padding: .3rem; border: 1px solid var(--bs-border-color); border-radius: .4rem; background: var(--bs-body-bg); box-shadow: 0 .2rem .8rem rgb(0 0 0 / .14);
           color: var(--bs-body-color); font-size: .8rem; font-style: normal; font-weight: 400; line-height: 1.4; white-space: normal; cursor: auto; }
.ble-pop .btn { --bs-btn-padding-y: .1rem; --bs-btn-padding-x: .5rem; --bs-btn-font-size: .8rem; }
.ble-err { color: var(--bs-danger-text-emphasis); }
</style>
