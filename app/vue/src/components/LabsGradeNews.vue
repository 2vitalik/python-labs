<script setup>
import { computed } from 'vue'

import { toneOf } from '../labsGrade.js'

// what came after the count of the grade for the labs (T545): the changes, the grade they may give — a dashed plate beside the
// solid one of the count — and the word to write to the teacher, who may not notice. `news` — labsGrade.js nowOf
const props = defineProps({ news: Object, grade: Number })
const same = computed(() => props.news.grade === props.grade)
</script>

<template>
  <div class="news">
    <div class="head">👀 Бачимо зміни після рахунку</div>
    <div class="body">
      <div v-if="news.grade !== null && !same" class="may">
        <span class="lg-plate maybe" :class="toneOf(news.grade)"><small>{{ news.tape ? 'до' : '≈' }}</small> {{ news.grade }}</span>
        <span>може стати<br>після перевірки</span>
      </div>
      <ul>
        <li v-if="news.coins !== null">🪙 Монеток зараз <b>{{ news.coins }}</b>, було {{ news.was }}</li>
        <li v-if="news.held">{{ news.tape ? '🎥 Є відео захисту — його ще не враховано' : '🎓 Захист уже відбувся — його ще не враховано' }}</li>
        <li v-if="news.held && news.nodemo">🎬 Відеодемки ще нема — вона обовʼязкова</li>
        <li v-if="same">👌 Оцінка та сама{{ news.nodemo && !news.held ? ', доки нема відеодемки' : '' }}</li>
      </ul>
    </div>
    <p>✍️ <span><b>Напиши викладачеві в Telegram</b>, щоб перевірив і оновив оцінку, — сам він може не помітити</span></p>
  </div>
</template>

<style scoped>
.news { margin-top: .7rem; padding: .5rem .7rem .55rem; border: 2px solid var(--bs-warning); border-radius: .5rem; background: color-mix(in srgb, var(--bs-warning-bg-subtle) 55%, var(--bs-body-bg)); }
.head { font-size: 1.05rem; font-weight: 700; }
.body { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 1.1rem; margin-top: .4rem; }
.may { display: flex; align-items: center; gap: .7rem; font-size: .85rem; line-height: 1.25; }
.maybe { outline-style: dashed; background: var(--bs-body-bg); }
.maybe small { font-size: 1.5rem; font-weight: 600; }
ul { margin: 0; padding: 0; list-style: none; font-size: .95rem; }
li { padding-left: 1.6em; text-indent: -1.6em; }  /* a second line goes under the words, not the emoji */
.news p { display: flex; gap: .4rem; margin: .5rem 0 0; font-size: 1rem; line-height: 1.35; }
</style>
