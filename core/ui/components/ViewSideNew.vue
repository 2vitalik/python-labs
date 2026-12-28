<script setup>
import { inject, nextTick, ref, watch } from 'vue'

import { dragging } from '../viewSideDrag.js'
import Icon from './Icon.vue'

// «＋ папка» under the tree of the side panel (T514): a click or N turns the line into a field, a path makes a folder inside
// another; Enter — make it, Esc — leave it. It shares its line with «сюди — без папки» (ViewSide.vue): that one shows while
// a view is dragged
const side = inject('viewSide')
const field = ref()
watch(() => side.fresh, async (on) => {
  if (!on) return
  await nextTick()
  field.value?.focus()
  field.value?.setSelectionRange(on.text.length, on.text.length)
})
const leave = () => side.fresh?.text === side.fresh?.start && (side.fresh = null)  // nothing typed
</script>

<template>
  <form v-if="side.fresh" class="vsn-line" :class="{ away: dragging() }" @submit.prevent="side.create()">
    <Icon name="folder" />
    <input ref="field" v-model="side.fresh.text" class="form-control form-control-sm" placeholder="назва папки" aria-label="Назва нової папки"
           title="Вкладена — шляхом: «Шаблони / Лаба 3»&#10;Enter — створити, Esc — скасувати" @keydown.esc.prevent.stop="side.cancel()" @blur="leave">
  </form>
  <button v-else type="button" class="vsn vsn-line" :class="{ away: dragging() }" title="Нова папка (N)" @click="side.type()"><Icon name="plus" /> папка</button>
</template>

<style scoped>
.vsn-line { position: relative; display: flex; align-items: center; gap: .3rem; width: 100%; height: 1.75rem; margin: -1.75rem 0 0; padding: 0 .3rem; border: 0; border-radius: .3rem;
            background: none; color: var(--bs-secondary-color); text-align: start; }  /* relative — over the hidden words it shares the line with */
.vsn:hover { background: var(--bs-tertiary-bg); color: var(--act-add); }
.vsn:focus-visible { outline: 2px solid var(--bs-primary); outline-offset: -2px; }
.vsn-line.away { visibility: hidden; }
.vsn-line input { min-height: 0; height: 1.6rem; padding: 0 .4rem; }
</style>
