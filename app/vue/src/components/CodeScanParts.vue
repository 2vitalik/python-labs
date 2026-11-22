<script setup>
import { vHint } from '@core/hint.js'
import CodeScanPeek from './CodeScanPeek.vue'

// what a card names, as pills (T401): found — green, a link to its line on GitHub, the proofs under the mouse; found
// but not enough («2 з 3») — the same link, dashed amber; a check of what must not be there («без open поза with») passed —
// green with no line to show; not found — grey dashed, nothing to follow. The count (`got`) only where the part is not done:
// there it says how much is missing, on a done one it is noise («51 з 4»)
defineProps({ parts: Array })
</script>

<template>
  <span class="pills">
    <template v-for="(p, i) in parts" :key="i">
      <CodeScanPeek v-if="p.refs.length" :refs="p.refs">
        <a class="pill" :class="{ short: !p.ok }" :href="p.refs[0].url" target="_blank" rel="noopener">{{ p.label }}<span v-if="p.got && !p.ok" class="got">{{ p.got }}</span></a>
      </CodeScanPeek>
      <span v-else v-hint="p.ok ? 'сайт перевірив увесь код: так і є' : 'цього в коді не знайдено'" class="pill" :class="{ miss: !p.ok }">{{ p.label }}<span
        v-if="p.got && !p.ok" class="got">{{ p.got }}</span></span>
    </template>
  </span>
</template>

<style scoped>
.pills { display: flex; flex-wrap: wrap; gap: .25rem; min-width: 0; }
/* a pill keeps its line while it fits; a longer one (a phone) wraps inside itself, its count under the label — nothing is cut */
.pill { display: inline-flex; flex-wrap: wrap; align-items: baseline; gap: 0 .3rem; max-width: 100%; padding: 0 .45rem; border: 1px solid var(--bs-success-border-subtle);
        border-radius: 1rem; background: color-mix(in srgb, var(--bs-success-bg-subtle) 55%, transparent); color: var(--bs-body-color);
        font-size: .74rem; line-height: 1.4; text-decoration: none; overflow-wrap: anywhere; }
a.pill:hover { border-color: var(--bs-success); text-decoration: underline; text-underline-offset: .15em; }
.pill.short { border-style: dashed; border-color: var(--bs-warning-border-subtle); background: color-mix(in srgb, var(--bs-warning-bg-subtle) 50%, transparent); }
a.pill.short:hover { border-color: var(--bs-warning); }
.pill.miss { border: 1px dashed var(--bs-border-color); background: none; color: var(--bs-secondary-color); }
.got { color: var(--bs-secondary-color); font-size: .68rem; }
</style>
