<script setup>
import { computed, onMounted, provide, reactive, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { claimFromScan, getMyScan, getStudentScan } from '../api.js'
import { layout, rankOf } from '../codeScan.js'
import { useEd } from '../ed.js'
import CodeScanFold from './CodeScanFold.vue'
import CodeScanHead from './CodeScanHead.vue'
import CodeScanList from './CodeScanList.vue'
import CodeScanSum from './CodeScanSum.vue'

// «У твоєму коді» (T401): what the site found in the student's repository, at the top of «💻 Код» — the owner adds it to
// the game from here. The teacher sees the same on the student's page, read-only until «Редагувати» (then the calls carry
// X-Game-Of and the claims are the student's). Nothing at all where the site does not show it (`see: false`), in a sample's
// sandbox, to another student, or while the route is not there. The rows say «у грі» by the game's claims: a click reloads
// the game (`ed.changed`), the new claims come into the table below and the rows turn with them
const ed = useEd()
const data = ref(null)
const rank = ref(null)
const view = computed(() => layout(data.value, ed.claims, rank.value))
const mine = computed(() => ed.editable && !ed.teacher)
const s = reactive({
  quick: computed(() => !!data.value?.quick), why: computed(() => data.value?.why || 'map'), can: computed(() => ed.editable), teacher: computed(() => ed.teacher),
  cant: 'додати за студента — «Редагувати» вгорі сторінки', busy: false, open: '', error: '',
  setOpen: (task) => { s.open = task; s.error = '' }, add,
})
provide('code-scan', s)

onMounted(async () => {
  const get = ed.sandbox ? null : ed.editable ? getMyScan : ed.judge && ed.nick ? () => getStudentScan(ed.nick) : null
  data.value = await get?.().catch(() => null)
  rank.value = rankOf(view.value)
})

async function add(tasks, notes = {}) {
  s.busy = true
  s.error = ''
  try {
    await claimFromScan({ tasks, notes })
    s.open = ''
    await ed.changed()
  } catch (e) {
    s.error = e.status === 422 ? 'Сайт не прийняв: картку вже не знайдено в коді або рядок закороткий — онови сторінку' : e.message
  } finally {
    s.busy = false
  }
}
</script>

<template>
  <div v-if="data?.see" class="scan">
    <div v-if="!data.scan" class="sline">
      <Icon name="branch" />
      <template v-if="data.github === false">У профілі {{ mine ? '' : 'студента ' }}нема посилання на GitHub — сайту нема що читати<template v-if="mine">:
        <RouterLink to="/my/profile#github">додати</RouterLink></template></template>
      <template v-else>Сайт ще не читав {{ mine ? 'твій репозиторій' : 'репозиторій студента' }}</template>
    </div>
    <div v-else class="group-box vstack gap-1" data-dock>
      <CodeScanHead :scan="data.scan" :title="mine ? 'У твоєму коді' : 'У коді студента'" />
      <CodeScanSum :view />
      <div v-if="s.error" class="text-danger small">{{ s.error }}</div>
      <div><CodeScanList :groups="view.labs" /></div>
      <CodeScanFold label="ще нема в коді" :count="view.counts.none"><CodeScanList :groups="view.none" /></CodeScanFold>
      <CodeScanFold label="сайт сам не бачить" :count="view.counts.blind"><CodeScanList :groups="view.blind" /></CodeScanFold>
    </div>
  </div>
</template>

<style scoped>
.scan { --ttl: clamp(10rem, 36%, 20rem); }
.sline { font-size: .8rem; color: var(--bs-secondary-color); }
</style>
