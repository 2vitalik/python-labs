<script setup>
import { ref } from 'vue'

import { moved, useDragSort } from '../dragSort.js'
import { useTable } from '../tableCtx.js'
import BrickSave from './BrickSave.vue'
import BrickShelf from './BrickShelf.vue'
import BrickTies from './BrickTies.vue'
import ColPick from './ColPick.vue'
import Icon from './Icon.vue'
import Reveal from './Reveal.vue'
import SetupLost from './SetupLost.vue'
import SetupName from './SetupName.vue'
import SetupRow from './SetupRow.vue'

// the panel «Групи» (T315 §4, T460 §4): the levels of grouping in rows — the first splits the rows, the next splits each
// group — put in order by dragging, ✕ takes one off; «＋ рівень» takes any column (a number by its value, a date by its day);
// «Без груп» — everyone in one list. Over them the ready groupings and the one named, under all — saved as a brick (T474);
// a level changed by hand makes a brick's grouping the view's own
const t = useTable()
const adding = ref(false)
const ids = () => t.groupCols.map((c) => c.id)
const drag = useDragSort((from, to) => t.set({ group: moved(ids(), from.i, to.i) }))
function add(col) {
  t.set({ group: [...ids(), col.id] })
  adding.value = false
}
</script>

<template>
  <div>
    <BrickShelf kind="group" />
    <BrickTies kind="group" />
    <SetupRow v-for="(c, i) in t.groupCols" :key="c.id" v-bind="drag.item(i)" off="Прибрати рівень" @off="t.set({ group: ids().filter((x) => x !== c.id) })">
      <span class="lv-n">{{ i + 1 }}</span><SetupName :col="c" />
    </SetupRow>
    <SetupLost kind="group" />
    <div v-if="!t.groupCols.length" class="small text-secondary">Без груп — усі одним списком</div>
    <div class="d-flex align-items-center gap-2 mt-2">
      <button type="button" class="btn btn-sm btn-add py-0" :class="{ active: adding }" :aria-expanded="adding" @click="adding = !adding"><Icon name="plus" /> рівень</button>
      <button v-if="t.groupCols.length" type="button" class="btn btn-sm btn-outline-secondary py-0 ms-auto" title="Зняти всі рівні — усі одним списком"
              @click="t.set({ group: [] })">Без груп</button>
    </div>
    <Reveal :show="adding"><ColPick class="mt-2" :skip="ids()" @pick="add" /></Reveal>
    <BrickSave kind="group" class="lv-foot" />
  </div>
</template>

<style scoped>
.lv-n { flex-shrink: 0; width: 1rem; color: var(--bs-secondary-color); font-size: .72rem; text-align: end; }
.lv-foot { margin-top: .6rem; padding-top: .45rem; border-top: 1px solid var(--bs-border-color-translucent); }
</style>
