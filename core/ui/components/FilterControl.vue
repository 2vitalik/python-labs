<script setup>
import { computed } from 'vue'

import { facets, hasValue, optionLabel, picks, yes as says } from '../table.js'
import { useTable } from '../tableCtx.js'
import FilterField from './FilterField.vue'
import FilterLines from './FilterLines.vue'
import FilterValues from './FilterValues.vue'
import Icon from './Icon.vue'
import TableDateCond from './TableDateCond.vue'

// one column's filter condition, by what its cells hold (T315 §5, T460 §3), in a header's menu and in «Фільтри» alike: yes ·
// no; answers ticked, with their counts over `rows`; a text of a few values ticked, of many — a substring; from–to; a date.
// `set` — the new condition, '' for none; ✕ takes it off, the one way to — `bare`: the owner draws that ✕ itself
const props = defineProps({ col: { type: Object, required: true }, spec: { type: String, default: '' }, rows: { type: Array, default: () => [] }, bare: Boolean })
const emit = defineEmits(['set'])
const FEW = 14  // a text column of no more values than this is ticked from a list
const t = useTable()
const set = (s) => emit('set', s)
const flip = (s) => set(props.spec === s ? '' : s)
const yes = computed(() => says(props.col))
const empty = computed(() => props.rows.filter((r) => !hasValue(props.col.get(r))).length)
const counts = computed(() => Object.fromEntries(facets(props.col, props.rows).map((f) => [f.id, f.n])))
const chosen = computed(() => (props.spec && props.spec !== '+' ? props.spec.split(',') : []))
const pick = (id) => set((chosen.value.includes(id) ? chosen.value.filter((x) => x !== id) : [...chosen.value, id]).join())
const answers = computed(() => Object.entries(props.col.options || {}).map(([id, o]) => ({ id, label: optionLabel(o), n: counts.value[id] || 0 })))
const anyOrNone = computed(() => [{ id: '+', label: 'є будь-що', n: props.rows.length - empty.value, quiet: true }, { id: '-', label: 'порожньо', n: empty.value, quiet: true }])
// a text's values over the whole list, not the rows left: one filtered away stays to be ticked back. A substring the view
// already has keeps its field; a value with a comma cannot stand in =a,b
const values = computed(() => (props.col.type !== 'text' ? []
  : [...new Set((t?.data?.rows || props.rows).map((r) => props.col.get(r)).filter(hasValue).map(String))].sort((a, b) => a.localeCompare(b, 'uk', { numeric: true }))))
const typed = !['', '+', '-'].includes(props.spec) && props.spec[0] !== '='
const listed = computed(() => props.col.type === 'text' && !typed && (props.spec[0] === '=' || (values.value.length <= FEW && !values.value.some((v) => v.includes(',')))))
</script>

<template>
  <div class="fc">
    <div class="fc-body">
      <div v-if="yes" class="d-flex gap-1">
        <button type="button" class="opt" :class="{ on: spec === '1' }" @click="flip('1')">так <i>{{ counts['1'] || 0 }}</i></button>
        <button type="button" class="opt" :class="{ on: spec === '0' }" @click="flip('0')">ні <i>{{ rows.length - (counts['1'] || 0) }}</i></button>
      </div>
      <div v-else-if="picks(col)">
        <FilterLines :items="answers" :chosen @pick="pick" />
        <FilterLines :items="anyOrNone" :chosen="spec === '+' ? ['+'] : chosen" keep @pick="(id) => (id === '+' ? flip('+') : pick('-'))" />
      </div>
      <template v-else>
        <FilterValues v-if="listed" :col :values :spec :rows class="fc-vals mb-1" @set="set" />
        <FilterField v-else-if="col.type === 'number' || col.type === 'text'" :col :spec @set="set" />
        <TableDateCond v-else-if="col.type === 'date'" :spec @set="set" />
        <div class="d-flex gap-1">
          <button type="button" class="opt" :class="{ on: spec === '+' }" @click="flip('+')">є <i>{{ rows.length - empty }}</i></button>
          <button type="button" class="opt" :class="{ on: spec === '-' }" @click="flip('-')">{{ col.type === 'date' ? 'нема' : 'порожньо' }} <i>{{ empty }}</i></button>
        </div>
      </template>
    </div>
    <button v-if="!bare" type="button" class="iact mini" :class="{ 'fc-idle': !spec }" title="Зняти умову" :tabindex="spec ? 0 : -1" @click="set('')"><Icon name="x" /></button>
  </div>
</template>

<style scoped>
.fc { display: flex; align-items: flex-start; gap: .35rem; font-size: .85rem; }
.fc-body { flex: 1; min-width: 0; }
.fc-idle { visibility: hidden; }  /* holds its place: the control does not widen as the condition comes and goes */
.fc-vals { max-height: 16rem; overflow-y: auto; }
.opt { border: 1px solid var(--bs-border-color); border-radius: .35rem; background: none; color: var(--bs-body-color); padding: .1rem .5rem; white-space: nowrap; }
.opt:hover { background: var(--bs-tertiary-bg); }
.opt.on { background: var(--bs-warning-bg-subtle); border-color: var(--bs-warning-border-subtle); }
i { font-style: normal; font-size: .78em; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; }
</style>
