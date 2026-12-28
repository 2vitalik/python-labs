<script setup>
import Icon from '@core/components/Icon.vue'

// the small print of the grade for the labs (T545): a sentence a line, as in GradeNotice
</script>

<template>
  <div class="notes">
    <p><Icon name="sigma" class="ic" /><span><b>У заліковку</b> лектор ставить середнє між оцінкою за лаби й тестами</span></p>
    <p><Icon name="cap" class="ic" /><span><b>Тести й підсумок</b> називає лектор — тут лише лаби</span></p>
    <p><Icon name="info" class="ic" /><span><b>Оцінка попередня:</b> остаточну фіксує викладач після перевірки</span></p>
    <p><Icon name="send" class="ic" /><span><b>Бачиш помилку або щось доздав</b> — напиши викладачеві в Telegram</span></p>
  </div>
</template>

<style scoped>
.notes { margin-top: .75rem; padding-top: .5rem; border-top: 1px dotted var(--bs-border-color); color: var(--bs-secondary-color); font-size: .82rem; line-height: 1.35; }
.notes p { display: flex; gap: .45rem; margin: 0; }
.notes p + p { margin-top: .2rem; }
.notes b { font-weight: 600; }
.ic { flex: none; margin-top: .14rem; color: var(--bs-primary); }
</style>
