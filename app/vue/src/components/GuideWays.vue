<script setup>
import { COUNTERS, ELSE, OR, SIDES, TOUCH } from '../guideRules.js'
import GuideRule from './GuideRule.vue'

// the customs the words carry (T419), each shown on a pair of rules
const WAYS = [
  { head: '«×» чи «стає на»', rules: TOUCH, whys: ['×', 'стає на'],
    text: '«×» — А натикається на Б: крок ще не зроблено, його можна не пустити (стіна, ящик, ворог, куля). «Стає на» — крок зроблено, А вже на клітині Б (монета, вихід, пастка).' },
  { head: 'А і Б', rules: [SIDES], whys: ['А і Б'],
    text: 'У ЯКЩО й ТО «А» і «Б» — ті самі, що в КОЛИ. Тут Б — Ворог, А — Куля: правило каже про обох, не називаючи їх удруге.' },
  { head: 'Лічильники', rules: COUNTERS, whys: ['± життя', 'те саме'],
    text: '«± життя» — це лічильник «життя», «± очки» — «очки». Сталі імена: життя · очки · час · ходи · рівень; свої — як хочеш, аби однаково всюди.' },
  { head: 'АБО — два правила', rules: OR, whys: ['перше', 'друге'],
    text: 'Програє, якщо торкнувся ворога АБО став на шипи: кожна подія — своє правило з тим самим ТО.' },
  { head: 'ІНАКШЕ — друге правило із запереченням', rules: ELSE, whys: ['якщо так', 'інакше'],
    text: 'Двері пускають далі з ключем, а без ключа кажуть «зачинено»: друге правило — та сама подія, умова з «не».' },
]
</script>

<template>
  <div v-for="w in WAYS" :key="w.head" class="way">
    <h3 class="h6 mb-1">{{ w.head }}</h3>
    <p class="small text-secondary mb-2">{{ w.text }}</p>
    <div class="pair"><GuideRule v-for="(r, i) in w.rules" :key="i" :rule="r" :why="w.whys[i]" /></div>
  </div>
</template>

<style scoped>
.way { margin-bottom: 1.1rem; }
.pair { display: grid; grid-template-columns: repeat(auto-fit, minmax(20rem, 1fr)); gap: .5rem; }
@media (max-width: 575px) { .pair { grid-template-columns: 1fr; } }
</style>
