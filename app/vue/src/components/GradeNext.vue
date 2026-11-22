<script setup>
import { computed } from 'vue'

import { vocab } from '../catalog.js'
import { goldOf, gradeOf, steps, woodFor, woodOf } from '../grade.js'

// the grade's small print (the page «Бали», grading T395): how far the next step is, and what the claimed grade asks
// for besides coins — a defense from 70 and from 80, gold cards over 85
const props = defineProps({ coins: Object })
const fmt = (n) => String(+n.toFixed(1)).replace('.', ',')
const lines = computed(() => {
  const wood = woodOf(props.coins.claimed), gold = goldOf(props.coins.claimed), { over, cards } = vocab.value.grade.gold
  const grade = gradeOf(wood, gold), step = steps().find((g) => woodFor(g) > wood)
  return [
    step && `до ${step} ще ${fmt(Math.ceil(woodFor(step) - wood))} 🌱`,
    grade >= 80 ? '80+ — з онлайн-захистом' : grade >= 70 ? '70+ — з асинхронним захистом' : '',
    gradeOf(wood) > over && gold < cards && `понад ${over} рахує золото: карток ${gold} з ${cards}`,
  ].filter(Boolean)
})
</script>

<template>
  <div v-if="lines.length" class="next">
    <span v-for="l in lines" :key="l">{{ l }}</span>
    <span><RouterLink to="/score">як рахується</RouterLink></span>
  </div>
</template>

<style scoped>
.next { display: flex; flex-wrap: wrap; gap: 0 .35rem; max-width: 19rem; margin-top: .2rem; font-size: .72rem; color: var(--bs-secondary-color); }
.next span:not(:last-child)::after { content: '·'; margin-left: .35rem; }  /* the dot stays with what it follows when the line wraps */
.next a { text-decoration: none; border-bottom: 1px dashed; }
</style>
