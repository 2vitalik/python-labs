<script setup>
import { computed, ref, watchPostEffect } from 'vue'

import { sectionsOf } from '../aiOutline.js'
import { zones } from '../catalog.js'

// an outline of «Описати словами» read (T392): each `##` section under the heading of its page section — the section's
// icon and its category's colour; «Гра», «Код», «Зміни наявного», «Плани» stay neutral, the last two with a line of what
// becomes of them. The lines the helper is not sure of — «(?)», «— не сказано» — wear the warning tint. With `marks`
// (step 1, T400) the line a question of «Уточни» is about wears its number and turns calm once answered; `lit` — the
// question under the mouse, its line lit; the mouse over a numbered line tells its question (`lit`)
const props = defineProps({ text: String, marks: { type: Array, default: () => [] }, lit: { type: String, default: '' } })
const emit = defineEmits(['lit'])
const parts = computed(() => sectionsOf(props.text, props.marks))
const color = (head) => (head && zones.value[head.zone]?.color) || 'var(--bs-secondary-border-subtle)'
const root = ref()
watchPostEffect(() => {
  if (!parts.value.length) return  // read here so that a line drawn anew is lit again
  root.value?.querySelectorAll('[data-q]').forEach((n) => n.classList.toggle('lit', n.dataset.q === props.lit))
})
const over = (e) => emit('lit', e.target.closest?.('[data-q]')?.dataset.q || '')
</script>

<template>
  <div ref="root" class="ai-outline" @mouseover="over" @mouseleave="emit('lit', '')">
    <div v-for="(s, i) in parts" :key="i" class="osec" :style="{ '--c': color(s.head) }">
      <div v-if="s.title" class="ohead">{{ s.head ? `${s.head.icon} ` : '' }}{{ s.title }}</div>
      <div v-if="s.note" class="onote">{{ s.note }}</div>
      <div class="obody" v-html="s.html"></div>
    </div>
  </div>
</template>

<style scoped>
.ai-outline { display: flex; flex-direction: column; gap: .45rem; font-size: .86rem; overflow-wrap: anywhere; }
.ohead { padding-left: .45rem; border-left: 4px solid var(--c); font-weight: 700; line-height: 1.35; }
.onote { padding-left: calc(.45rem + 4px); font-size: .76rem; color: var(--bs-secondary-color); }
.obody { padding-left: calc(.45rem + 4px); }
.obody :deep(p), .obody :deep(ul), .obody :deep(ol) { margin: .1rem 0 0; }
.obody :deep(ul), .obody :deep(ol) { padding-left: 1.1rem; }
.obody :deep(.doubt), .obody :deep(.settled) { --tint: var(--bs-warning); border-radius: .2rem; background: color-mix(in srgb, var(--tint) 18%, transparent);
                                                box-shadow: 0 0 0 .12rem color-mix(in srgb, var(--tint) 18%, transparent); transition: box-shadow .15s; }
/* answered: the place is settled — a calm tint, the answer small under the line */
.obody :deep(.settled) { --tint: var(--bs-success); background: color-mix(in srgb, var(--tint) 10%, transparent); }
.obody :deep(.qsaid) { display: block; font-size: .78rem; color: var(--bs-success-text-emphasis); }
.obody :deep(.lit) { box-shadow: 0 0 0 .14rem color-mix(in srgb, var(--tint) 65%, transparent); }
.obody :deep(:is(.doubt, .settled) + :is(.doubt, .settled)) { margin-top: .3rem; }
</style>
