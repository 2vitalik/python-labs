<script setup>
import { computed } from 'vue'

import FoldName from '@core/components/FoldName.vue'
import { useTaskFilter } from '../taskFilter.js'
import { SEARCH_OFF, zoneFold, zoneShut } from '../taskFolds.js'
import TaskGroups from './TaskGroups.vue'
import ZoneNav from './ZoneNav.vue'

// the catalog itself: the row of categories, then the cards by category and subcategory. On /tasks the filter is the
// address; in a window over a game's page (T318) it is the window's own, the categories are the place's, and the sections
// carry no ids — the page under the window has sections of the same names. On /tasks a category folds under its heading
// and a subcategory under its own (T415, taskFolds.js); one picked in the filter has no heading to fold by and is open
const props = defineProps({ game: { type: String, default: '' } })
const { f, set, counts, grouped, zonesIn, subsIn, local } = useTaskFilter(props.game)
// a place with one category has it chosen from the start: its subcategories are the row to pick from
const only = computed(() => (local && Object.keys(zonesIn.value).length === 1 ? Object.keys(zonesIn.value)[0] : ''))
const zone = computed(() => f.value.zone || only.value)
const off = computed(() => (f.value.q ? SEARCH_OFF : ''))
const subOff = computed(() => off.value || (f.value.sub ? 'Цю підкатегорію вибрано у фільтрі — вона відкрита' : ''))
</script>

<template>
  <ZoneNav :zones="zonesIn" :subs="subsIn" :counts="counts" :zone :sub="f.sub"
           @select="(z, s) => set({ zone: z, sub: s })" />

  <p v-if="!grouped.length" class="text-secondary mt-3">Нічого не знайдено — спробуй інші слова чи зніми фільтри.</p>
  <section v-for="z in grouped" :id="local ? null : 'zone-' + z.key" :key="z.key" class="zone noflash mb-4">
    <h2 v-if="!zone" class="h6 zone-head" :class="{ pale: !counts[z.key] }" :style="{ '--zc': z.color }">
      <template v-if="local">{{ z.icon }} {{ z.title }} <span class="count">{{ counts[z.key] || 0 }}</span></template>
      <FoldName v-else :k="zoneFold(z.key)" all="категорії" :off>{{ z.icon }} {{ z.title }} <span class="count">{{ counts[z.key] || 0 }}</span></FoldName>
    </h2>
    <TaskGroups v-if="zone || local || !zoneShut(z.key, f.q)" :zone="z.key" :color="z.color" :subs="z.subs" :bare="local" :off="subOff" />
  </section>
</template>

<style scoped>
.zone { scroll-margin-top: 1rem; }
.zone-head {
  color: var(--zc); font-weight: 700;
  border-bottom: 2px solid color-mix(in srgb, var(--zc) 30%, var(--bs-body-bg));
  padding-bottom: .25rem; margin-bottom: .75rem;
}
[data-bs-theme=dark] .zone-head { color: color-mix(in srgb, var(--zc) 60%, #fff); }
.pale { opacity: .55; }  /* a category with nothing in the core, under «Основа» (T407) */
.count { font-weight: 400; opacity: .55; font-size: .85em; }
</style>
