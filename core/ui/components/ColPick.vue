<script setup>
import { computed, onMounted, ref } from 'vue'

import { mark, words } from '../pick.js'
import { bySection, match } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import { rel } from '../tableViews.js'
import ColWhy from './ColWhy.vue'
import SetupName from './SetupName.vue'

// one column picked out of all («＋ фільтр», «＋ рівень», «＋ ще за…»): the catalog's search (tableCatalog.js), then the
// columns the view shows, then the rest by sections — a lab's columns only for «this lab», by their relative id. Each its
// icon and name, under it its about in a grey line — or why the search found it. Enter takes the first. `only` — which
// columns will do; `skip` — the ids already taken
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
const inView = computed(() => fit(t.shown))
const rest = computed(() => {
  const seen = new Set(t.shown.map((c) => c.key))
  const all = fit(t.cols.filter((c) => !seen.has(c.key) && (!c.lab || c.lab === t.state.lab)).map((c) => ({ ...c, id: c.lab ? rel(c.key, c.lab) : c.key })))
  return bySection(all).map((s) => ({ ...s, cols: [...s.cols].sort((a, b) => !!a.off - !!b.off) }))  // those empty on this site — last, and said so
})
const first = () => inView.value[0] || rest.value[0]?.cols[0]
const enter = () => first() && emit('pick', first())
onMounted(() => find.value?.focus({ preventScroll: true }))
</script>

<template>
  <div>
    <input ref="find" v-model="q" type="search" class="form-control form-control-sm" placeholder="Знайти колонку: назва, опис, значок" @keydown.enter.prevent="enter">
    <div class="cp-list">
      <template v-for="s in [{ cat: 'у виді', cols: inView }, ...rest]" :key="s.cat">
        <template v-if="s.cols.length">
          <div class="cp-cap">{{ s.cat }}</div>
          <button v-for="c in s.cols" :key="c.key" type="button" class="cp-row" :class="{ off: c.off }" @click="emit('pick', c)">
            <SetupName :col="c" :qs="qs" />
            <ColWhy v-if="c.why" :why="c.why" :qs="qs" class="cp-sub" />
            <span v-else-if="c.off" class="cp-sub">{{ c.off }}</span>
            <span v-else-if="c.about" class="cp-sub" v-html="mark(c.about, qs)"></span>
          </button>
        </template>
      </template>
      <div v-if="!inView.length && !rest.length" class="small text-secondary p-1">Нічого не знайдено</div>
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
