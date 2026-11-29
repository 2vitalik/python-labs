<script setup>
import Icon from '@core/components/Icon.vue'

// the grade's small print under the wallet and the grade (T423), a line each (T425, Vitalik: «лаконічніше»): a guide
// the check may lower; a missed deadline is −3, not counted here yet; the prices are a test
</script>

<template>
  <div class="grade-notice">
    <p><Icon name="info" class="ic" /><span><b>Орієнтир, не оцінка:</b> заявлене ще перевіримо — число може зменшитись</span></p>
    <p><Icon name="alarm" class="ic" /><span><b>Пропущений дедлайн — мінус 3 бали;</b> тут ще не враховано</span></p>
    <p><Icon name="flask" class="ic" /><span><b>Бали тестові:</b> ціни ще підлаштуємо — швидше вгору, ніж униз</span></p>
  </div>
</template>

<style scoped>
.grade-notice { padding: .4rem .65rem; border: 1px solid var(--bs-warning-border-subtle); border-left: 3px solid var(--bs-warning); border-radius: .5rem;
                background: var(--bs-warning-bg-subtle); font-size: .78rem; line-height: 1.35; }
.grade-notice p { display: flex; gap: .45rem; margin: 0; }
.grade-notice p + p { margin-top: .2rem; }
.ic { flex: none; margin-top: .12rem; color: var(--bs-warning-text-emphasis); }
.grade-notice b { font-weight: 600; }
</style>
