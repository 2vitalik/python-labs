<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import { mark } from '@core/pick.js'
import { plural } from '@core/plural.js'
import { stepTo } from '../emoji/walk.js'
import { useEd } from '../ed.js'
import { wordItems } from '../items.js'
import { picOf } from '../wordPics.js'
import { shelves, usedIn } from '../wordShelves.js'
import WordFoot from './WordFoot.vue'
import WordPic from './WordPic.vue'

// the rule word picker's panel (T419), inside a Pop: a search, «усі слова» remembered in the browser, the words as tiles
// in columns under quiet group headings, the strip that explains the word in hand. Arrows walk the tiles, Enter takes one
const props = defineProps({ dic: String, value: String })
const emit = defineEmits(['pick'])
const ed = useEd()
const KEY = 'rule-words-all'
const all = ref((() => { try { return localStorage.getItem(KEY) === '1' } catch { return false } })())
watch(all, (on) => { try { localStorage.setItem(KEY, on ? '1' : '0') } catch { /* private window */ } })
const q = ref('')
const cursor = ref(-1)
const hover = ref(-1)
const input = ref()
const list = ref()

const items = computed(() => wordItems(props.dic))
const view = computed(() => shelves(items.value, { value: props.value, used: usedIn(ed?.rules, props.dic), all: all.value, q: q.value }))
const parts = computed(() => { let n = 0; return view.value.list.map((s) => ({ ...s, start: (n += s.items.length) - s.items.length })) })
const flat = computed(() => view.value.list.flatMap((s) => s.items))
const current = computed(() => items.value.find((it) => it.key === props.value))
const shown = computed(() => flat.value[hover.value >= 0 ? hover.value : cursor.value] || current.value)

watch([q, all], () => {
  cursor.value = q.value.trim() ? 0 : -1
  hover.value = -1
  if (list.value) list.value.scrollTop = 0
})
onMounted(() => matchMedia('(pointer: coarse)').matches || nextTick(() => input.value?.focus({ preventScroll: true })))

function key(e) {
  const step = { ArrowDown: 'down', ArrowUp: 'up', ArrowRight: 1, ArrowLeft: -1 }[e.key]
  if (e.key === 'Enter') {
    e.preventDefault()
    e.stopPropagation()  // not the form's Enter around the picker
    const it = flat.value[cursor.value]
    if (it) emit('pick', it)
  } else if (step && (typeof step === 'string' || !q.value)) {
    e.preventDefault()
    const cells = [...list.value.querySelectorAll('.tile')]
    cursor.value = cursor.value < 0 ? 0 : stepTo(cells, cursor.value, step)
    hover.value = -1
    cells[cursor.value]?.scrollIntoView({ block: 'nearest' })
  }
}
</script>

<template>
  <div class="wg">
    <div class="top">
      <input ref="input" v-model="q" class="form-control form-control-sm" placeholder="пошук: стає на, монета, шкода…" autocomplete="off"
             spellcheck="false" aria-label="пошук слова" @keydown="key">
      <label v-if="view.shelved" class="form-check form-switch small m-0 all">
        <input v-model="all" type="checkbox" class="form-check-input"> усі слова ({{ view.total }})
      </label>
    </div>
    <div ref="list" class="list" @mousedown.prevent @mouseleave="hover = -1">
      <section v-for="s in parts" :key="s.title">
        <div v-if="s.title" class="grp" :class="{ own: s.title === 'з твоїх правил' }">{{ s.title }}</div>
        <div class="tiles">
          <button v-for="(it, n) in s.items" :key="it.key" type="button" tabindex="-1" class="tile"
                  :class="{ act: s.start + n === cursor, on: it.key === value, off: it.off }" @click="emit('pick', it)" @mousemove="hover = s.start + n">
            <WordPic :spec="picOf(dic, it.key)" :size="2.1" />
            <span class="lbl" v-html="mark(it.title, view.qs)" />
            <span v-if="it.why" class="why" v-html="mark(it.why, view.qs)" />
            <Icon v-if="it.key === value" name="done" class="tick text-success" />
          </button>
        </div>
      </section>
      <button v-if="view.more" type="button" class="more" @click="all = true">ще {{ view.more }} {{ plural(view.more, 'слово', 'слова', 'слів') }}</button>
      <div v-if="!flat.length" class="none">Нічого не знайшлось — спробуй інше слово або «інше (словами)».</div>
    </div>
    <WordFoot :item="shown" :dic :qs="view.qs" :now="shown === current" />
  </div>
</template>

<style scoped>
.wg { display: flex; flex-direction: column; gap: .35rem; }
.top { display: flex; align-items: center; gap: .75rem; }
.top .form-control { flex: 1 1 auto; }
.all { flex-shrink: 0; white-space: nowrap; }
.list { height: min(28rem, calc(100vh - 21rem)); margin-inline: -.3rem; padding-inline: .3rem; overflow-y: auto; overscroll-behavior: contain; }
.grp { position: sticky; top: 0; z-index: 1; padding: .2rem 0 .05rem; background: var(--bs-body-bg); font-size: .65rem; font-weight: 700;
       letter-spacing: .04em; text-transform: uppercase; color: var(--bs-secondary-color); }
.grp.own { color: var(--bs-primary-text-emphasis); }
.tiles { display: grid; grid-template-columns: repeat(auto-fill, minmax(8.5rem, 1fr)); gap: .15rem; }
.tile { position: relative; display: flex; flex-direction: column; align-items: center; gap: .1rem; padding: .2rem .25rem .2rem;
        border: 1px solid transparent; border-radius: .4rem; background: none; color: inherit; font-size: .76rem; line-height: 1.15; text-align: center; }
.tile:hover { background: var(--bs-tertiary-bg); }
.tile.on { border-color: var(--bs-success-border-subtle); background: var(--bs-success-bg-subtle); }
.tile.act { box-shadow: inset 0 0 0 2px color-mix(in srgb, var(--bs-primary) 70%, transparent); }
.tile.off { opacity: .7; border-style: dashed; border-color: var(--bs-border-color); }
.lbl { display: -webkit-box; overflow: hidden; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
.why { display: block; max-width: 100%; overflow: hidden; font-size: .66rem; color: var(--bs-secondary-color); text-overflow: ellipsis; white-space: nowrap; }
.tick { position: absolute; top: .2rem; right: .25rem; }
.more { display: block; margin: .3rem auto .2rem; padding: .15rem .6rem; border: 1px dashed var(--bs-border-color); border-radius: .4rem;
        background: none; font-size: .8rem; color: var(--bs-link-color); }
.none { padding: .5rem .1rem; font-size: .8rem; color: var(--bs-secondary-color); }
@media (max-width: 575px) { .tiles { grid-template-columns: repeat(2, 1fr); } }
</style>
