<script setup>
import { computed, onMounted, ref } from 'vue'

import { vHint } from '../hint.js'
import { words } from '../pick.js'
import { SRC, catalog } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import { rel } from '../tableViews.js'
import ColOwn from './ColOwn.vue'
import ColSection from './ColSection.vue'
import Icon from './Icon.vue'

// the catalog of columns (T315 §3, T470 §7): a search through names, abouts, headers, keys and answers; a filter by where the
// values come from; then the sections — a lab's columns once, for «this lab» (they go in by a relative id, the view then
// serves every lab) or for a lab picked by its number — and one's own columns, made and changed right here: their form
// takes the catalog's place (ColOwn; the header's menu of a column opens it too)
const t = useTable()
const q = ref('')
const src = ref('')
const lab = ref(0)  // 0 — «ця лаба»; N — lab N itself
const find = ref()
const qs = computed(() => words(q.value))
const SOURCES = [['', 'усі'], ...Object.entries(SRC)]
const shownKeys = computed(() => new Set(t.shown.map((c) => c.key)))
const sections = computed(() => catalog(t.cols.filter((c) => !c.lab || c.lab === (lab.value || t.state.lab))
  .map((c) => ({ ...c, id: c.lab && !lab.value ? rel(c.key, c.lab) : c.key })), { q: q.value, src: src.value, quiet: t.quiet, shown: (c) => shownKeys.value.has(c.key) }))
onMounted(() => find.value?.focus({ preventScroll: true }))
</script>

<template>
  <div class="cat">
    <Transition name="cat-swap" mode="out-in">
      <ColOwn v-if="t.ui.field" :key="t.ui.field.key || '+'" />
      <div v-else>
        <div class="cat-top">
          <input ref="find" v-model="q" type="search" class="form-control form-control-sm cat-find" placeholder="Знайти колонку: назва, опис, значок">
          <div class="cat-chips"><span class="cat-cap">джерело:</span>
            <button v-for="[k, w] in SOURCES" :key="k" type="button" :class="{ on: src === k }" :aria-pressed="src === k" @click="src = k">{{ w }}</button></div>
        </div>
        <div class="cat-list">
          <ColSection v-for="s in sections" :key="s.cat" :sec="s" :qs="qs">
            <div v-if="s.cat === 'Лаба'" class="cat-chips">
              <button v-hint="'Колонки «цієї лаби»: вид покаже їх для тієї лаби, на яку повернутий'" type="button" :class="{ on: !lab }" @click="lab = 0">ця лаба ({{ t.state.lab }})</button>
              <button v-for="l in t.data.labs" :key="l.n" v-hint="`Колонки саме лаби ${l.n} — щоб поставити поруч дві лаби`" type="button" :class="{ on: lab === l.n }"
                      @click="lab = l.n">{{ l.n }}</button>
            </div>
          </ColSection>
          <div v-if="!sections.length" class="small text-secondary mt-2">Нічого не знайдено</div>
        </div>
        <button type="button" class="btn btn-sm btn-add mt-2" @click="t.ui.field = {}"><Icon name="plus" /> своя колонка</button>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.cat { min-width: 0; }
.cat-top { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem .6rem; }
.cat-find { flex: 1 1 12rem; width: auto; }
.cat-cap { color: var(--bs-secondary-color); }
.cat-list { max-height: min(58vh, 30rem); margin-top: .35rem; padding-right: .35rem; overflow-y: auto; }
.cat-chips { display: flex; flex-wrap: wrap; align-items: center; gap: .2rem; margin: .1rem 0 .25rem; font-size: .75rem; }
.cat-chips button { padding: 0 .4rem; border: 1px solid transparent; border-radius: .3rem; background: none; color: var(--bs-secondary-color); }
.cat-chips button:hover { background: var(--bs-tertiary-bg); }
.cat-chips button.on { border-color: var(--bs-border-color); background: var(--bs-secondary-bg); color: var(--bs-body-color); }
.cat-swap-enter-active, .cat-swap-leave-active { transition: opacity .15s ease; }
.cat-swap-enter-from, .cat-swap-leave-to { opacity: 0; }
</style>
