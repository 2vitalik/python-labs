<script setup>
import { computed, onMounted, ref } from 'vue'

import { mark, words } from '../pick.js'
import { norm } from '../search.js'
import { bySection, match } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import { rel } from '../tableViews.js'
import ColWhy from './ColWhy.vue'
import SetupName from './SetupName.vue'

// one column picked out of all («＋ фільтр», «＋ рівень», «＋ ще за…», a part of a composite cell): the catalog's search
// (tableCatalog.js), then the columns the view shows, then the rest by sections — a lab's columns only for «this lab», by
// their relative id. Each its icon and name, under it its about in a grey line — or why the search found it. A search puts
// those found by their very name on top: Enter takes the first row. `only` — which columns will do; `skip` — the ids taken
const props = defineProps({ only: Function, skip: { type: Array, default: () => [] } })
const emit = defineEmits(['pick'])
const t = useTable()
const q = ref('')
const find = ref()
const qs = computed(() => words(q.value))
const taken = computed(() => new Set(props.skip.map((id) => t.col(id)?.key)))
const fit = (list) => list.flatMap((c) => {
  const m = (!props.only || props.only(c)) && !taken.value.has(c.key) && match(c, qs.value)
  return m ? [{ ...c, why: m.why }] : []
})
// by its very name: each word of the search begins a word of it («стан» — «Стан», not «Останній»)
const named = (c) => qs.value.length > 0 && qs.value.every((w) => norm(c.name).split(/[^\p{L}\p{N}]+/u).some((p) => p.startsWith(w)))
const begins = (c) => norm(c.name).startsWith(qs.value[0])
const lists = computed(() => {
  const seen = new Set(t.shown.map((c) => c.key))
  const inView = fit(t.shown)
  const rest = fit(t.cols.filter((c) => !seen.has(c.key) && (!c.lab || c.lab === t.state.lab)).map((c) => ({ ...c, id: c.lab ? rel(c.key, c.lab) : c.key })))
  const other = (list) => list.filter((c) => !named(c))
  return [{ cat: 'за назвою', cols: [...inView, ...rest].filter(named).sort((a, b) => begins(b) - begins(a)) }, { cat: 'у виді', cols: other(inView) },
    ...bySection(other(rest)).map((s) => ({ ...s, cols: [...s.cols].sort((a, b) => !!a.off - !!b.off) }))]  // those empty on this site — last, and said so
    .filter((s) => s.cols.length)
})
const enter = () => lists.value[0] && emit('pick', lists.value[0].cols[0])
onMounted(() => find.value?.focus({ preventScroll: true }))
</script>

<template>
  <div>
    <input ref="find" v-model="q" type="search" class="form-control form-control-sm" placeholder="Знайти колонку: назва, опис, значок" @keydown.enter.prevent="enter">
    <div class="cp-list">
      <template v-for="s in lists" :key="s.cat">
        <div class="cp-cap">{{ s.cat }}</div>
        <button v-for="c in s.cols" :key="c.key" type="button" class="cp-row" :class="{ off: c.off }" @click="emit('pick', c)">
          <SetupName :col="c" :qs="qs" />
          <ColWhy v-if="c.why" :why="c.why" :qs="qs" class="cp-sub" />
          <span v-else-if="c.off" class="cp-sub">{{ c.off }}</span>
          <span v-else-if="c.about" class="cp-sub" v-html="mark(c.about, qs)"></span>
        </button>
      </template>
      <div v-if="!lists.length" class="small text-secondary p-1">Нічого не знайдено</div>
    </div>
  </div>
</template>

<style scoped>
.cp-list { max-height: 17rem; margin-top: .3rem; overflow-y: auto; }
.cp-cap { margin: .4rem .35rem .1rem; font-size: .66rem; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--bs-secondary-color); }
.cp-row { display: flex; flex-direction: column; width: 100%; min-width: 0; padding: .15rem .35rem; border: 0; border-radius: .3rem; background: none; color: inherit;
          font-size: .82rem; text-align: start; }
.cp-row:hover, .cp-row:focus-visible { background: var(--bs-tertiary-bg); }
.cp-row > .sn { max-width: 100%; }
.cp-row.off { opacity: .6; }
.cp-sub { display: block; max-width: 100%; overflow: hidden; padding-left: 1.55rem; color: var(--bs-secondary-color); font-size: .72rem; line-height: 1.3;
          white-space: nowrap; text-overflow: ellipsis; }
</style>
