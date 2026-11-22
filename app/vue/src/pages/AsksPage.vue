<script setup>
import { ref } from 'vue'

import Crumbs from '@core/components/Crumbs.vue'
import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { getAsks } from '../api.js'
import { loadCatalog } from '../catalog.js'
import AskCard from '../components/AskCard.vue'

// the teacher's «Запити» (T319): the cards «за запитом» students added to their games, the most asked first; under each —
// the requests with the students' sentences, and what the teacher does with them (AskCard, AskRow)
const items = ref(null)  // null — not loaded yet: «Запитів нема» is not said before the answer
const count = ref(0)  // the cards still waiting: an opened card or an accepted request keep their lines till the page is asked anew
const error = ref('')
async function load() {
  error.value = ''
  try {
    items.value = await getAsks()
    count.value = items.value.length
  } catch (e) {
    error.value = e.message
  }
}
const recount = () => getAsks().then((r) => (count.value = r.length), () => {})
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
    <AskCard v-for="a in items" :key="a.task.slug" :ask="a" class="mb-3" @changed="load" @status="recount" />
    <p v-if="items && !items.length" class="text-secondary text-center mt-4">Запитів нема</p>
  </div>
</template>

<style scoped>
.count { font-weight: 400; opacity: .55; }
</style>
