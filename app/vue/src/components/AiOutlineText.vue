<script setup>
import { computed } from 'vue'

import { sectionsOf } from '../aiOutline.js'
import { zones } from '../catalog.js'

// an outline of «Описати словами» read (T392): each `##` section under the heading of its page section — the section's
// icon and its category's colour; «Гра», «Код», «Зміни наявного», «Плани» stay neutral, the last two with a line of what
// becomes of them. The lines the helper is not sure of — «(?)», «— не сказано» — wear the warning tint
const props = defineProps({ text: String })
const parts = computed(() => sectionsOf(props.text))
const color = (head) => (head && zones.value[head.zone]?.color) || 'var(--bs-secondary-border-subtle)'
</script>

<template>
  <div class="ai-outline">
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
.obody :deep(.doubt) { border-radius: .2rem; background: color-mix(in srgb, var(--bs-warning) 18%, transparent);
                       box-shadow: 0 0 0 .12rem color-mix(in srgb, var(--bs-warning) 18%, transparent); }
.obody :deep(.doubt + .doubt) { margin-top: .3rem; }
</style>
