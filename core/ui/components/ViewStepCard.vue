<script setup>
import { computed } from 'vue'

import { ago } from '../activity.js'
import { fmtWhen } from '../labs.js'
import { useTable } from '../tableCtx.js'
import { diff } from '../tableDiff.js'
import { toSaved } from '../tableViews.js'
import Icon from './Icon.vue'

// a step's card under the mouse (T460 §5): its words whole, when it was, how its look differs from the one on screen, and
// two ways on — back to it, or keep it as a view of its own. Fixed by the chip `box` (ViewSteps puts it in <body>): moves nothing
const p = defineProps({ s: { type: Object, required: true }, box: { type: Object, required: true } })
const emit = defineEmits(['go', 'keep'])
const t = useTable()
const MOST = 8
const W = 336
const SIGN = { add: ['plus', 'додано'], del: ['minus', 'прибрано'], chg: ['arrow', 'змінено'], move: ['sort', 'переставлено'] }
const d = computed(() => diff(p.s.query, toSaved(t.told), t.cols, t.state.lab))
const when = computed(() => (Date.now() - Date.parse(p.s.at) < 3600e3 ? ago(p.s.at) : fmtWhen(p.s.at)))
// under the chip, or over it where the window ends
const place = computed(() => ({
  left: `${Math.max(8, Math.min(p.box.left, innerWidth - W - 8))}px`,
  ...(innerHeight - p.box.bottom > 280 ? { top: `${p.box.bottom + 6}px` } : { bottom: `${innerHeight - p.box.top + 6}px` }),
}))
</script>

<template>
  <div class="vstep shadow border rounded bg-body" :style="{ ...place, width: `${W}px` }">
    <div class="head"><b>{{ s.n }}</b> {{ s.text || (s.kind === 'start' ? 'початок' : 'зміна') }}</div>
    <div class="when" :title="fmtWhen(s.at)">{{ when }}<template v-if="s.n === t.trail.cur"> · ти тут</template></div>
    <p v-if="d.same" class="mb-0 text-secondary">Це те, що на екрані</p>
    <template v-else>
      <div class="cap">Цей крок → те, що на екрані</div>
      <div v-for="(l, i) in d.lines.slice(0, MOST)" :key="i" class="line" :title="SIGN[l.kind][1]">
        <Icon :name="SIGN[l.kind][0]" :class="l.kind" /><span><span class="what">{{ l.what }}</span> {{ l.text }}</span>
      </div>
      <div v-if="d.lines.length > MOST" class="more">ще {{ d.lines.length - MOST }}</div>
    </template>
    <div class="d-flex flex-wrap gap-2 mt-2">
      <button type="button" class="btn btn-sm btn-outline-secondary" :disabled="d.same" :title="d.same ? 'Цей вигляд і так на екрані' : 'Поставити цей вигляд на екран; пізніші кроки лишаться'" @click="emit('go')">
        Повернутись сюди</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" title="Перейти на цей крок і зберегти його вигляд окремим видом" @click="emit('keep')">
        <Icon name="plus" /> Зберегти цей вигляд…</button>
    </div>
  </div>
</template>

<style scoped>
.vstep { position: fixed; z-index: 1045; max-width: calc(100vw - 16px); padding: .55rem .65rem; font-size: .85rem; }
.head { overflow-wrap: anywhere; }
.when, .more { font-size: .78rem; color: var(--bs-secondary-color); }
.when { margin-bottom: .35rem; }
.cap { margin-bottom: .1rem; font-size: .68rem; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--bs-secondary-color); }
.line { display: flex; align-items: baseline; gap: .35rem; }
.line .icon { position: relative; top: .1em; flex-shrink: 0; color: var(--bs-secondary-color); }
.line .icon.add { color: var(--bs-success); }
.line .icon.del { color: var(--bs-danger); }
.what { color: var(--bs-secondary-color); }
</style>
