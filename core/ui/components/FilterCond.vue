<script>
import { yes } from '../table.js'

// what a new condition starts with — a condition is never empty: «так» for a checkmark or a link, «є» for the rest
export const fresh = (col) => (yes(col) ? '1' : '+')
</script>

<script setup>
import { computed } from 'vue'

import { BRICK, isBrick, slugOf } from '../bricks.js'
import { matches } from '../studentSearch.js'
import { useTable } from '../tableCtx.js'
import { dropCond, passesWhere, setCond } from '../tableWhere.js'
import FilterControl from './FilterControl.vue'
import Icon from './Icon.vue'
import SetupName from './SetupName.vue'

// one condition of «Фільтри» (T460 §3): «не», its column, ✕, what it asks. It counts over the rows the rest of the filter
// leaves — its alternatives do not narrow what it adds — so its numbers hold still while it is clicked. Emptied, it goes
// back to its start instead of vanishing under the mouse: ✕ alone takes it off. A condition whose column (or brick) is gone — pale
const props = defineProps({ c: { type: Object, required: true }, i: { type: Number, required: true }, j: { type: Number, required: true } })
const t = useTable()
const base = computed(() => {
  const { any, rows } = t.where
  const rest = any ? (rows[props.i] || []).filter((_, m) => m !== props.j).map((x) => [x]) : rows.filter((_, k) => k !== props.i)
  return (t.data?.rows || []).filter((r) => matches(r, t.state.q) && passesWhere({ any: false, rows: rest }, r))
})
const put = (patch) => t.setWhere(setCond(t.state.where, props.i, props.j, patch))
const lost = computed(() => (isBrick(props.c.id) ? `Цеглинки «${slugOf(props.c.id)}»` : `Колонки ${props.c.id}`))  // what is gone
</script>

<template>
  <div class="fcond" :class="{ gone: !c.col }">
    <div class="fcond-head">
      <template v-if="c.col">
        <button type="button" class="fcond-not" :class="{ on: c.not }" :aria-pressed="c.not" @click="put({ not: !c.not })"
                :title="c.not ? '«не»: лишає тих, хто під умову не підходить — клік: як є' : '«не» — навпаки: лишити тих, хто під умову не підходить'">не</button>
        <SetupName :col="c.col" class="fw-semibold" />
      </template>
      <span v-else class="text-truncate" :title="`${lost} уже нема — умова нічого не важить`">{{ c.not ? 'не ' : '' }}<template v-if="isBrick(c.id)">{{ BRICK }} {{ slugOf(c.id) }}</template><template v-else>{{ c.id }} {{ c.spec }}</template></span>
      <button type="button" class="iact mini ms-auto" title="Зняти умову" @click="t.setWhere(dropCond(t.state.where, i, j))"><Icon name="x" /></button>
    </div>
    <FilterControl v-if="c.col" :col="c.col" :spec="c.spec" :rows="base" bare @set="(spec) => put({ spec: spec || fresh(c.col) })" />
  </div>
</template>

<style scoped>
.fcond { flex: 1 1 11rem; min-width: 0; max-width: 100%; }
.fcond.gone { opacity: .55; }
.fcond-head { display: flex; align-items: center; gap: .35rem; min-width: 0; margin-bottom: .25rem; }
.fcond-not { flex-shrink: 0; padding: 0 .3rem; border: 1px solid var(--bs-border-color); border-radius: .3rem; background: none;
             color: var(--bs-tertiary-color); font-size: .72rem; line-height: 1.35; }
.fcond-not:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.fcond-not.on { background: var(--bs-warning-bg-subtle); border-color: var(--bs-warning-border-subtle); color: var(--bs-body-color); font-weight: 600; }
</style>
