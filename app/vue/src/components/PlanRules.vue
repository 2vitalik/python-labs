<script setup>
import Icon from '@core/components/Icon.vue'
import { fmtWhen } from '@core/labs.js'

// the rule of the plan of defense in a frame of its own (T428): what the next deadline wants and what a higher defense
// costs later. `next` — the deadline ahead, none once all have passed
defineProps({ next: Object })
</script>

<template>
  <div class="rules">
    <template v-if="next">
      <p><Icon name="alarm" class="ic" /><span><b>Щоб дедлайн {{ next.lab }}<template v-if="next.due"> ({{ fmtWhen(next.due, true) }})</template> зарахувався,</b> на обраний захист має вистачити ☘️</span></p>
      <p><Icon name="warn" class="ic" /><span><b>Захочеш потім на вищий захист,</b> а ☘️ на нього не вистачало — цей дедлайн пропущено: мінус 3&nbsp;бали</span></p>
    </template>
    <template v-else>
      <p><Icon name="alarm" class="ic" /><span><b>Дедлайн зараховано,</b> якщо тоді на твій захист вистачило ☘️</span></p>
      <p><Icon name="warn" class="ic" /><span><b>Підеш на вищий захист,</b> а ☘️ на нього тоді не вистачило — мінус 3&nbsp;бали за кожен такий дедлайн</span></p>
    </template>
  </div>
</template>

<style scoped>
.rules { margin-top: .6rem; padding: .4rem .65rem; border: 1px solid var(--bs-danger-border-subtle); border-left: 3px solid var(--bs-danger); border-radius: .5rem;
         background: color-mix(in srgb, var(--bs-danger-bg-subtle) 40%, var(--bs-body-bg)); font-size: .82rem; line-height: 1.35; }
.rules p { display: flex; gap: .45rem; margin: 0; }
.rules p + p { margin-top: .2rem; }
.rules b { font-weight: 600; }
.ic { margin-top: .15rem; color: var(--act-miss); }
</style>
