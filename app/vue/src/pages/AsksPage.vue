<script setup>
import { computed, ref } from 'vue'

import Crumbs from '@core/components/Crumbs.vue'
import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { getAsks } from '../api.js'
import { loadCatalog } from '../catalog.js'
import AskCard from '../components/AskCard.vue'
import OwnAsk from '../components/OwnAsk.vue'

// the teacher's «Запити» (T319): the cards «за запитом» students added to their games, the most asked first; under each —
// the requests with the students' sentences, and what the teacher does with them (AskCard, AskRow). Above them — the students'
// own cards (T443, OwnAsk): what the catalog lacked, the dearest first, those with a claim still waiting before the decided
const items = ref(null)  // null — not loaded yet: «Запитів нема» is not said before the answer
const count = ref(0)  // the cards still waiting: an opened card or an accepted request keep their lines till the page is asked anew
const error = ref('')
const isOwn = (a) => a.task.status === 'idea'
const waits = (a) => a.claims.some((c) => c.status !== 'accepted')
const VALUE = ['wood', 'tin', 'bronze', 'silver', 'gold', 'crown']
const own = computed(() => (items.value || []).filter(isOwn)
  .sort((a, b) => waits(b) - waits(a) || VALUE.indexOf(b.task.coin) - VALUE.indexOf(a.task.coin) || a.task.title.localeCompare(b.task.title)))
const asks = computed(() => (items.value || []).filter((a) => !isOwn(a)))
const counted = (list) => list.filter((a) => !isOwn(a) || waits(a)).length
async function load() {
  error.value = ''
  try {
    items.value = await getAsks()
    count.value = counted(items.value)
  } catch (e) {
    error.value = e.message
  }
}
const recount = () => getAsks().then((r) => (count.value = counted(r)), () => {})
load()
loadCatalog()  // «Відкрити для всіх» saves the catalog's card; the move to another card picks from it
</script>

<template>
  <div>
    <Crumbs :items="[['/method', 'Методичка'], ['/tasks', 'Таски'], 'Запити']" />
    <div data-dock class="mb-3">
      <h1 class="h2 mb-2 d-flex align-items-center gap-2">Запити<span v-if="items" class="count fs-5">{{ count }}</span><span class="tip-dock" /></h1>
      <Tip id="asks-page">Картки за запитом, які студенти додали в ігри
        <ul>
          <li>Найчастіші зверху; під карткою — їхні пояснення</li>
          <li><Icon name="check" /> «Відкрити для всіх» кладе картку в основу</li>
          <li>тоді всі запити на неї стають звичайними заявками</li>
        </ul>
        <div class="mt-1">На окремий запит можна</div>
        <ul>
          <li>відповісти рядком чи повернути його</li>
          <li>зарахувати лише цьому студентові</li>
          <li>перенести на іншу картку</li>
        </ul>
      </Tip>
    </div>
    <div v-if="error" class="alert alert-danger">{{ error }}</div>
    <template v-if="own.length">
      <h2 class="h5 mb-2">💡 Свої картки <span class="count">{{ own.filter(waits).length }}</span></h2>
      <Tip id="asks-own" class="mb-2">Картки, яких у каталозі не було: студент дав назву, речення й ціну — вона вже в його орієнтирі
        <ul>
          <li>клік по монетці — твоя ціна, студент побачить її рядком на заявці</li>
          <li><Icon name="check" /> «В каталог» — картка стає «за запитом» для всіх</li>
          <li>уже є така картка — «перенести на іншу картку»: своя зникне</li>
        </ul>
      </Tip>
      <OwnAsk v-for="a in own" :key="a.task.slug" :ask="a" class="mb-3" @changed="load" @status="recount" />
      <h2 v-if="asks.length" class="h5 mt-4 mb-2">🙋 За запитом</h2>
    </template>
    <AskCard v-for="a in asks" :key="a.task.slug" :ask="a" class="mb-3" @changed="load" @status="recount" />
    <p v-if="items && !items.length" class="text-secondary text-center mt-4">Запитів нема</p>
  </div>
</template>

<style scoped>
.count { font-weight: 400; opacity: .55; }
</style>
