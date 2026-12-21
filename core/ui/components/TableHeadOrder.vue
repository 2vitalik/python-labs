<script setup>
import { computed } from 'vue'

import { useTable } from '../tableCtx.js'
import { sortOf } from '../tableViews.js'
import Icon from './Icon.vue'

// the order part of a column's menu (T460 §4): sort by it either way — a check on the way in force — or as one more level,
// or take it off; group by it instead of the groups there are, or as one more level. The menu's own styles dress it
const props = defineProps({ c: { type: Object, required: true } })
const t = useTable()
const id = props.c.id
const levels = computed(() => t.state.sort.map(sortOf))
const mine = computed(() => levels.value.find((l) => l.id === id))
const others = computed(() => levels.value.length > (mine.value ? 1 : 0))
const unsort = () => t.set({ sort: t.state.sort.filter((s) => sortOf(s).id !== id) })
function sort(desc) {
  if (mine.value?.desc === desc) unsort()
  else if (mine.value) t.set({ sort: t.state.sort.map((s) => (sortOf(s).id === id ? (desc ? '-' : '') + id : s)) })  // its level among several kept
  else t.sortBy(id, desc)
}
const g = computed(() => t.state.group)
const at = computed(() => g.value.indexOf(id))
const grouped = computed(() => g.value.length > (at.value < 0 ? 0 : 1))  // by other columns too
const groupWord = computed(() => (at.value < 0 ? 'Групувати за цим' : g.value.length === 1 ? 'Зняти групування' : 'Групувати лише за цим'))
const groupTip = computed(() => (at.value < 0 && g.value.length ? `Замість груп, що є: ${t.groupCols.map((x) => x.short).join(' › ')}` : ''))
</script>

<template>
  <div>
    <div v-for="desc in [false, true]" :key="String(desc)" class="d-flex align-items-center">
      <button type="button" class="it" :class="{ on: mine?.desc === desc }" :aria-pressed="mine?.desc === desc"
              :title="mine?.desc === desc ? 'Ще клік — без сортування за цим' : others && !mine ? 'Замість сортування, що є' : ''" @click="sort(desc)">
        <Icon :name="desc ? 'down' : 'up'" /> Сортувати за {{ desc ? 'спаданням' : 'зростанням' }}<Icon v-if="mine?.desc === desc" name="check" class="ms-auto" /></button>
      <button v-if="!mine && others" type="button" class="lvl" title="Лишити те сортування, що є, і додати це наступним рівнем" @click="t.sortBy(id, desc, true)">＋ ще рівнем</button>
    </div>
    <button v-if="mine" type="button" class="it" :title="others ? 'Прибрати цю колонку з порядку; решта рівнів лишається' : 'Рядки — як у списку'" @click="unsort">
      <Icon name="x" /> Зняти сортування</button>
    <div class="d-flex align-items-center">
      <button type="button" class="it" :class="{ on: at >= 0 }" :title="groupTip" @click="t.groupBy(id)">
        <Icon name="layers" /> {{ groupWord }}<span v-if="at >= 0 && g.length > 1" class="ms-auto lv">рівень {{ at + 1 }}</span></button>
      <button v-if="grouped" type="button" class="lvl" :class="{ off: at >= 0 }" :title="at < 0 ? 'Лишити групи, що є, і додати цю наступним рівнем' : 'Прибрати лише цей рівень'"
              @click="t.groupBy(id, true)">{{ at < 0 ? '＋ рівнем' : '− рівень' }}</button>
    </div>
  </div>
</template>
