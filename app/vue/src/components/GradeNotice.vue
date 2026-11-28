<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { missed } from '../defensePlan.js'
import { gradeText } from '../grade.js'

// the grade's small print in sight, under the wallet and the grade (T423, Vitalik's words 2026-11-29): a guide that the
// check may lower; a missed deadline costs three points — what one, two, three would leave of this guide; the prices are
// a test. The misses themselves are not counted yet
const props = defineProps({ grade: Number })
const lose = computed(() => (props.grade === null || props.grade < 60 ? [] : missed(props.grade)))
</script>

<template>
  <div class="grade-notice">
    <p><Icon name="info" class="ic" /><span><b>Це орієнтир, не оцінка.</b> Заявлене ще не перевірене: після перевірки дублі, заглушки й те, чого нема в коді чи в демці, не зарахуються — число може зменшитись.</span></p>
    <p><Icon name="alarm" class="ic" /><span><b>Пропущений дедлайн — мінус 3 бали.</b>
      <template v-if="lose.length"> З {{ gradeText(grade) }}: один пропуск лишить {{ gradeText(lose[0].grade) }}, два — {{ gradeText(lose[1].grade) }}, три — {{ gradeText(lose[2].grade) }}.</template>
      Пропусків у числах вище ще нема: облік дедлайнів додамо трохи згодом.</span></p>
    <p><Icon name="flask" class="ic" /><span><b>Бали тестові.</b> Ціни монеток і шкалу ще підлаштуємо, коли побачимо, як вона працює, — швидше вгору, ніж униз.</span></p>
  </div>
</template>

<style scoped>
.grade-notice { padding: .4rem .65rem; border: 1px solid var(--bs-warning-border-subtle); border-left: 3px solid var(--bs-warning); border-radius: .5rem;
                background: var(--bs-warning-bg-subtle); font-size: .76rem; line-height: 1.35; }
.grade-notice p { display: flex; gap: .45rem; margin: 0; }
.grade-notice p + p { margin-top: .25rem; }
.ic { flex: none; margin-top: .12rem; color: var(--bs-warning-text-emphasis); }
.grade-notice b { font-weight: 600; }
</style>
