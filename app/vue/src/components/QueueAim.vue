<script setup>
import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'

// the grade a student aims at, in their own words (T448): the teacher alone reads it — a frame of its own and the lock
// say so before a word is typed
const aim = defineModel({ type: String, default: '' })
</script>

<template>
  <div class="aim">
    <div class="cap"><b><Icon name="lock" /> На яку оцінку&nbsp;йдеш</b> <span class="only">бачить лише викладач</span></div>
    <div>
      <GrowArea v-model="aim" class="form-control form-control-sm" maxlength="300"
                placeholder="напр.: 80–85, а вийде більше — чудово; або „головне — зарахувати“" />
      <div class="dhint mt-1">Однокурсники цього не побачать — ні в черзі, ні деінде.</div>
    </div>
  </div>
</template>

<style scoped>
/* the frame sticks out by its padding: the label and the field stay in the columns of the rows above */
.aim { display: grid; grid-template-columns: minmax(0, 1fr); gap: .2rem; margin: .4rem -.55rem 0; padding: .45rem .55rem .5rem;
       border: 1px solid var(--bs-info-border-subtle); border-radius: .45rem; background: color-mix(in srgb, var(--bs-info-bg-subtle) 55%, var(--bs-body-bg)); }
.cap { line-height: 1.25; }
.cap b { font-size: .95rem; font-weight: 600; }
.only { font-size: .8rem; font-weight: 600; color: var(--bs-info-text-emphasis); }
@media (min-width: 768px) {
  .aim { grid-template-columns: 10.5rem minmax(0, 1fr); column-gap: .6rem; align-items: start; }
  .cap { padding-top: .15rem; }
  .only { display: block; margin-top: .1rem; }
}
</style>
