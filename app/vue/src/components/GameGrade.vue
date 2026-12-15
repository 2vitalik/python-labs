<script setup>
import { onMounted, ref } from 'vue'

import { getGrade } from '../api.js'
import GradeGiven from './GradeGiven.vue'

// the grade after a defense over the game's numbers (T441): the owner's — with the answer to give, the teacher's look — with
// a newer word not sent yet. A request of its own: no grade or a failure, and the page is as it was. `graded` — the student
// has one: the plan of defense stops asking
const props = defineProps({ nick: String, mine: Boolean })
const emit = defineEmits(['graded'])
const card = ref(null)
onMounted(async () => {
  try {
    card.value = await getGrade(props.nick)
  } catch { /* the page does without */ }
  emit('graded', !!card.value?.told)
})
</script>

<template>
  <GradeGiven v-if="card?.told" :told="card.told" :wish="card.wish" :id="card.defense" :day="card.day" :left="card.left" :mine :draft="card.draft"
              :to="mine ? '/my/remarks' : `/defenses/${card.defense}`" @wish="(w) => (card.wish = w)" />
  <div v-else-if="card?.draft" class="group-box unsent">
    Оцінка <b>{{ card.draft.grade }}</b>{{ card.draft.final ? ', остаточна' : '' }} — студентові ще не надіслано ·
    <RouterLink :to="`/defenses/${card.draft.defense}`">сторінка захисту</RouterLink>
  </div>
</template>

<style scoped>
.unsent { font-size: .88rem; border-style: dashed; color: var(--bs-warning-text-emphasis); }
</style>
