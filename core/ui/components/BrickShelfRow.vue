<script setup>
import { computed } from 'vue'

import { partText, viewsText } from '../brickWords.js'
import { mark } from '../pick.js'
import { useTable } from '../tableCtx.js'
import Icon from './Icon.vue'

// a ready brick on a line of «Готові» (T474): a box where several may be tied (columns, filter), a dot where one is (grouping,
// sort), its name, what it is for, in how many views it stands. A click ties it in or takes it out; «лише це» — it alone in
// place of all that kind holds. `same` — the look's own part already is what it holds: a click names it. `narrow` — what it
// is for goes under the name and the count
const props = defineProps({ b: { type: Object, required: true }, same: Boolean, narrow: Boolean, qs: { type: Array, default: () => [] } })
const t = useTable()
const many = computed(() => ['cols', 'filter'].includes(props.b.kind))
const on = computed(() => t.isTied(props.b))
const ONLY = { cols: 'Замінити всі колонки цією цеглинкою', filter: 'Замінити весь фільтр цією цеглинкою' }
const SAME = 'Ця частина вигляду вже така сама — клік привʼяже її до цеглинки'
const hint = computed(() => [props.b.about, partText(props.b.kind, props.b.part, t.cols, t.state.lab), props.same && SAME].filter(Boolean).join('\n'))
</script>

<template>
  <div class="brow" :class="{ on, narrow }">
    <button type="button" class="brow-b" :aria-pressed="on" :title="hint" @click="t.tie(b, same)">
      <Icon v-if="many" :name="on ? 'boxcheck' : 'box'" class="brow-mark" />
      <span v-else class="brow-mark brow-dot" />
      <span class="brow-text">
        <span class="brow-title" v-html="mark(b.title, qs)" />
        <span v-if="b.about" class="brow-about" v-html="mark(b.about, qs)" />
      </span>
      <span v-if="same" class="brow-same">= така сама</span>
      <span class="brow-n">{{ viewsText(t.usesOf(b).length) }}</span>
    </button>
    <button v-if="many" type="button" class="brow-only" :title="ONLY[b.kind]" @click="t.tie(b, true)">лише це</button>
  </div>
</template>

<style scoped>
.brow { position: relative; }
.brow-b { display: flex; align-items: center; gap: .35rem; width: 100%; min-width: 0; padding: .1rem .3rem .1rem .15rem; border: 0; border-radius: .3rem;
          background: none; color: var(--bs-body-color); font-size: .82rem; line-height: 1.4; text-align: start; }
.brow-b:hover, .brow:focus-within .brow-b { background: var(--bs-tertiary-bg); }
.brow-mark { flex-shrink: 0; color: var(--bs-secondary-color); }
.brow.on .brow-mark { color: var(--bs-primary); }
.brow-dot { width: .78em; height: .78em; margin: 0 .11em; border: 1.5px solid currentColor; border-radius: 50%; }
.brow.on .brow-dot { background: radial-gradient(circle, currentColor 0 32%, transparent 38%); }
.brow-text { display: flex; flex: 1 1 auto; align-items: baseline; gap: .45rem; min-width: 0; }
.brow-title { flex-shrink: 0; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.brow.on .brow-title { font-weight: 600; }
.brow-about { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; color: var(--bs-secondary-color); font-size: .74rem; }
.brow.narrow .brow-b { display: grid; grid-template-columns: auto minmax(0, 1fr) auto auto; gap: 0 .35rem; }
.brow.narrow .brow-text { display: contents; }
.brow.narrow .brow-about { display: -webkit-box; grid-area: 2 / 2 / auto / -1; font-size: .7rem; line-height: 1.3; white-space: normal; -webkit-box-orient: vertical; -webkit-line-clamp: 2; }
.brow-same { flex-shrink: 0; color: var(--bs-secondary-color); font-size: .7rem; font-style: italic; white-space: nowrap; }
.brow-n { flex-shrink: 0; min-width: 4.2rem; color: var(--bs-secondary-color); font-size: .7rem; text-align: right; white-space: nowrap; }
/* lies over the count while the mouse or the focus is on the line: nothing in the line moves */
.brow-only { position: absolute; top: .1rem; right: .15rem; min-width: 4.4rem; padding: 0 .3rem; border: 0; border-radius: .3rem; background: var(--bs-tertiary-bg);
             color: var(--bs-secondary-color); font-size: .7rem; line-height: 1.6; text-align: right; text-decoration: underline dotted;
             text-underline-offset: .2em; opacity: 0; pointer-events: none; }
.brow:hover .brow-only, .brow:focus-within .brow-only { opacity: 1; pointer-events: auto; }
.brow-only:hover, .brow-only:focus-visible { color: var(--bs-body-color); }
</style>
