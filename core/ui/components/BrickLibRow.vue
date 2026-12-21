<script setup>
import { computed, reactive } from 'vue'

import { names } from '../brickLook.js'
import { saveBrick } from '../brickStore.js'
import { plural } from '../plural.js'
import { store } from '../viewStore.js'
import BrickLibArch from './BrickLibArch.vue'
import BrickLibEdit from './BrickLibEdit.vue'
import BrickLibPast from './BrickLibPast.vue'
import BrickLibUses from './BrickLibUses.vue'
import DateChip from './DateChip.vue'
import Reveal from './Reveal.vue'

// one brick in the library (T474), a line of its own: the name and the section, «для чого» under them — all changed in
// place; then quieter what it holds in words, and one line — the views that name it, whose it is, when it changed, how
// many times its content did; the views and the past contents open under the row. `list` — the id of the kind's sections
const props = defineProps({ brick: { type: Object, required: true }, text: { type: String, default: '' }, list: String })
const open = reactive({ uses: false, past: false })
const save = (patch) => saveBrick(props.brick.slug, patch)
const naming = computed(() => store.data.views.filter((v) => names(v.query, props.brick.slug)))
const live = computed(() => naming.value.filter((v) => !v.archived_at))
const uses = computed(() => {
  const [n, k] = [live.value.length, naming.value.length - live.value.length]
  if (!n) return k ? `живі види не вживають · ${k} в архіві` : 'ще ніде не вжито'
  return `ужито в ${n} ${plural(n, 'виді', 'видах', 'видах')}${k ? ` і ${k} в архіві` : ''}`
})
const times = (n) => `${n} ${plural(n, 'раз', 'рази', 'разів')}`
</script>

<template>
  <li :id="`brick-${brick.slug}`" class="brow" :class="{ arch: brick.archived_at }">
    <div class="brow-main">
      <div class="brow-body">
        <div class="brow-l1">
          <BrickLibEdit class="brow-title" :value="brick.title" :save="(title) => save({ title })" required placeholder="Назва цеглинки" />
          <BrickLibEdit class="brow-sec" :value="brick.section" :save="(section) => save({ section })" :list placeholder="Розділ">
            розділ: {{ brick.section }}
            <template #empty><span class="more-field">＋ розділ</span></template>
          </BrickLibEdit>
        </div>
        <BrickLibEdit class="brow-about" :value="brick.about" :save="(about) => save({ about })" placeholder="Для чого ця цеглинка">
          <template #empty><span class="more-field">＋ опис</span></template>
        </BrickLibEdit>
        <div class="brow-part" :title="text">{{ text }}</div>
        <div class="brow-meta">
          <button v-if="naming.length" type="button" class="part brow-dot" :aria-expanded="open.uses" @click="open.uses = !open.uses">{{ uses }}</button>
          <span v-else class="part">{{ uses }}</span>
          <span class="part">{{ (brick.by || '').split('@')[0] || 'сайту' }}</span>
          <span class="part">{{ brick.updated_at ? 'змінено' : 'зроблено' }} <DateChip :at="brick.updated_at || brick.created_at" plain /></span>
          <button v-if="brick.past?.length" type="button" class="part brow-dot" :aria-expanded="open.past" @click="open.past = !open.past">
            змінювалась {{ times(brick.past.length) }}</button>
        </div>
      </div>
      <BrickLibArch :brick :live="live.length" />
    </div>
    <Reveal :show="open.uses"><BrickLibUses :views="naming" class="brow-under" /></Reveal>
    <Reveal :show="open.past && !!brick.past?.length"><BrickLibPast :brick :live class="brow-under" /></Reveal>
  </li>
</template>

<style scoped>
.brow { padding: .4rem .3rem .45rem; border-bottom: 1px solid var(--bs-border-color-translucent); border-radius: .3rem; }
.brow:hover { background: color-mix(in srgb, var(--bs-tertiary-bg) 70%, transparent); }
.brow.arch:not(:focus-within) .brow-body { opacity: .55; }  /* pale at rest; a field open in it reads plain */
.brow-main { display: flex; align-items: flex-start; gap: .45rem; }
.brow-body { flex: 1; min-width: 0; }
.brow-l1 { display: flex; align-items: baseline; gap: .6rem; min-width: 0; }
.brow-title { min-width: 0; font-weight: 600; }
.brow-title:not(.open), .brow-about:not(.open) { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.brow-sec { flex: none; font-size: .76rem; color: var(--bs-secondary-color); }
.brow-about { display: block; width: fit-content; max-width: 100%; margin-top: .05rem; font-size: .85rem; color: var(--bs-secondary-color); }
.brow:not(:hover):not(:focus-within) .more-field { opacity: .55; }
/* what it holds: two lines at most, the whole of it under the mouse */
.brow-part { display: -webkit-box; overflow: hidden; margin-top: .1rem; font-size: .8rem; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
.brow-meta { display: flex; flex-wrap: wrap; align-items: center; margin-top: .1rem; font-size: .76rem; color: var(--bs-secondary-color); white-space: nowrap; }
.part + .part::before { content: '·'; display: inline-block; margin: 0 .4rem; text-decoration: none; }
.brow-dot { padding: 0; border: 0; background: none; color: inherit; text-decoration: underline dotted; text-underline-offset: .2em; }
.brow-dot:hover, .brow-dot[aria-expanded=true] { color: var(--bs-body-color); }
.brow-under { margin: .35rem 0 .1rem; }
</style>
