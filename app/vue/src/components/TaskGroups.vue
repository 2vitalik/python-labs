<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

import FoldName from '@core/components/FoldName.vue'
import Icon from '@core/components/Icon.vue'
import { isFolded } from '@core/fold.js'
import { subStyle } from '../catalog.js'
import { toggleMore } from '../coreMode.js'
import { subFold } from '../taskFolds.js'
import { useCardsMode } from '../taskFilter.js'
import { isUnfolded, unfoldAll } from '../unfold.js'
import { user } from '@core/user.js'
import IdeaPop from './IdeaPop.vue'
import TaskCard from './TaskCard.vue'
import TaskEdit from './TaskEdit.vue'
import TaskMoreRow from './TaskMoreRow.vue'

// a category's subcategories, each a full-width row (T274 §1): its cards dealt into as many columns as fit (≈320 px),
// the first part of the list into the first column. The columns are separate stacks: an unfolded card lengthens only its own.
// Under «Основа» the cards «за запитом» wait behind a word in the heading (T319, TaskMoreRow); a subcategory with nothing
// in the core is its pale name alone, neighbours of the kind share a line (T407) — a click opens it in place.
// `bare` — no ids on the subcategories: the catalog stands in a window over another page (T318) — and nothing folds there;
// on the page a subcategory folds to its heading (T415), `off` — why not just now (FoldName)
const props = defineProps({ zone: String, color: String, subs: Array, bare: Boolean, off: String })
const admin = computed(() => user.value?.status === 'admin')
const { s: mode } = useCardsMode()
const scope = (s) => `${props.zone}/${s.key}`
const shut = (s) => !props.bare && !props.off && isFolded(subFold(props.zone, s.key))
const subId = (s) => (props.bare ? null : `sub-${props.zone}-${s.key}`)
// the page's rows in the catalog's order: a subcategory with cards, or a run of the empty ones
const rows = computed(() => {
  const out = []
  for (const s of props.subs) {
    if (s.list.length) out.push({ key: s.key, subs: [s] })
    else if (out.at(-1)?.empty) out.at(-1).subs.push(s)
    else out.push({ key: `empty-${s.key}`, empty: true, subs: [s] })
  }
  return out
})
const adding = ref('')  // the subcategory whose «＋» opened a new card's form over its columns
const blank = (s) => ({ zone: props.zone, subzone: s.key, status: 'draft' })

const el = ref(null)
const cols = ref(3)
let ro
onMounted(() => {
  ro = new ResizeObserver(([e]) => { cols.value = Math.max(1, Math.floor(e.contentRect.width / 320)) })
  ro.observe(el.value)
})
onBeforeUnmount(() => ro?.disconnect())

// consecutive runs whose sizes differ by one at most: 7 cards in 3 columns → 3 · 2 · 2; 2 in 3 → 1 · 1 · empty
function split(list, n) {
  const size = Math.floor(list.length / n), extra = list.length % n
  let at = 0
  return Array.from({ length: n }, (_, i) => list.slice(at, (at += size + (i < extra ? 1 : 0))))
}
</script>

<template>
  <div ref="el">
    <template v-for="r in rows" :key="r.key">
    <div v-if="r.empty" class="empty-run d-flex flex-wrap mb-3">
      <button v-for="s in r.subs" :id="subId(s)" :key="s.key" type="button" class="empty-sub noflash" :style="subStyle(color, s.i)"
              :title="`Тут лише картки за запитом (${s.more}) — показати`" @click="toggleMore(mode, scope(s))">
        {{ s.icon }} {{ s.title }} <span class="count">＋{{ s.more }}</span>
      </button>
    </div>
    <div v-for="s in r.empty ? [] : r.subs" :id="subId(s)" :key="s.key" class="task-group noflash mb-3" :style="subStyle(color, s.i)">
      <div class="group-head d-flex flex-wrap align-items-center gap-1" :class="{ shut: shut(s) }">
        <span v-if="bare" class="text-nowrap">{{ s.icon }} {{ s.title }} <span class="count">{{ s.list.length }}</span></span>
        <FoldName v-else :k="subFold(zone, s.key)" all="підкатегорії" :off class="text-nowrap">{{ s.icon }} {{ s.title }} <span class="count">{{ s.list.length }}</span></FoldName>
        <template v-if="!shut(s)">
        <TaskMoreRow chip :scope="scope(s)" :n="s.more" class="ms-1" />
        <button type="button" class="iact ms-auto" :title="isUnfolded(scope(s)) ? 'згорнути всі картки' : 'розгорнути всі картки'"
                @click="unfoldAll(scope(s), !isUnfolded(scope(s)))">
          <Icon :name="isUnfolded(scope(s)) ? 'fold' : 'unfold'" />
        </button>
        <IdeaPop v-slot="{ toggle }" kind="idea" :zone :subzone="s.key">
          <button type="button" class="idea" title="Нема потрібної картки? Запропонуй її в цю підкатегорію" @click="toggle">💡 ідея</button>
        </IdeaPop>
        <button v-if="admin" type="button" class="iact add" title="Нова картка в цій підкатегорії" @click="adding = s.key">
          <Icon name="plus" />
        </button>
        </template>
      </div>
      <TaskEdit v-if="adding === s.key && !shut(s)" :task="blank(s)" class="mb-2" @done="adding = ''" />
      <div v-if="s.list.length && !shut(s)" class="d-flex gap-3 align-items-start">
        <div v-for="(col, ci) in split(s.list, cols)" :key="ci" class="col-stack">
          <TaskCard v-for="t in col" :key="t.id" :task="t" />
        </div>
      </div>
    </div>
    </template>
  </div>
</template>

<style scoped>
.col-stack { flex: 1 1 0; min-width: 0; }
.task-group { padding-left: .5rem; border-left: 3px solid var(--sc); }
.group-head { font-size: .85rem; font-weight: 600; color: var(--sc); margin-bottom: .25rem; }
.group-head .iact { width: 1.35rem; height: 1.35rem; font-size: .95rem; }
.group-head.shut { min-height: 1.35rem; margin-bottom: 0; }  /* folded, the heading keeps the height its buttons gave it */
.group-head :deep(.pop-panel) { color: var(--bs-body-color); }  /* the idea's panel opens inside the coloured head */
.count { font-weight: 400; opacity: .55; font-size: .85em; }
.idea { padding: .05rem .4rem; border: 0; border-radius: .3rem; background: none; font-size: .75rem; font-weight: 400; color: var(--act-add); white-space: nowrap; }
.idea:hover { background: color-mix(in srgb, var(--act-add) 12%, transparent); }
[data-bs-theme=dark] .group-head { color: color-mix(in srgb, var(--sc) 60%, #fff); }
/* nothing in the core here: the heading's own colour and bar, pale until the mouse comes */
.empty-run { gap: .2rem 1rem; }
.empty-sub { padding: 0 0 0 .5rem; border: 0; border-left: 3px solid var(--sc); background: none; color: var(--sc);
             font-size: .8rem; font-weight: 600; white-space: nowrap; opacity: .5; }
.empty-sub:hover, .empty-sub:focus-visible { opacity: 1; }
[data-bs-theme=dark] .empty-sub { color: color-mix(in srgb, var(--sc) 60%, #fff); opacity: .7; }  /* a pale word on a dark page is harder to read */
[data-bs-theme=dark] .empty-sub:hover, [data-bs-theme=dark] .empty-sub:focus-visible { opacity: 1; }
</style>
