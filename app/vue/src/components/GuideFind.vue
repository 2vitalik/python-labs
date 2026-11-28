<script setup>
import { picOf } from '../wordPics.js'
import WordPic from './WordPic.vue'

// how to find a word in the form's panel (T419)
const WAYS = [
  { pic: picOf('triggers', 'contact'), head: 'Основні — на першому екрані', text: 'Найчастіші слова кожного слота стоять плитками за групами. Наведи — унизу пояснення й приклад.' },
  { pic: '★+1', head: '«усі слова»', text: 'Перемикач угорі панелі відкриває рідші слова: пазли, покрокові ігри, інвентар. Панель памʼятає вибір.' },
  { pic: '?', head: 'Пошук розуміє синоніми', text: '«стіна», «смерть», «монета» — знайде слово, навіть якщо в підписі інші слова, і скаже, чому знайшов.' },
  { pic: picOf('effects', 'custom'), head: 'Нема слова — «інше (словами)»', text: 'Це чесний вихід: опиши своїми словами. Краще ясне речення, ніж чуже слово, яке значить інше.' },
]
</script>

<template>
  <div class="ways">
    <div v-for="w in WAYS" :key="w.head" class="way">
      <WordPic :spec="w.pic" :size="2.2" />
      <div><b>{{ w.head }}</b><div class="small text-secondary">{{ w.text }}</div></div>
    </div>
  </div>
</template>

<style scoped>
.ways { display: grid; grid-template-columns: repeat(auto-fill, minmax(18rem, 1fr)); gap: .6rem; }
.way { display: flex; align-items: center; gap: .7rem; }
.way > :first-child { flex: 0 0 4.5rem; }
</style>
