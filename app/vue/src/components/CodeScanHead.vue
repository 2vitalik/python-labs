<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { vHint } from '@core/hint.js'
import { fmtWhen } from '@core/labs.js'
import { brokenText, short } from '../codeScan.js'

// the panel's caption (T401): which commit the site read — a link to it on GitHub — and when it was made; the explanation
// of how it works, put away to an «ⓘ» at the caption's end; under it, the files the site could not read (worth fixing)
const props = defineProps({ scan: Object, title: String })
const sha = computed(() => props.scan.head?.sha)
const broken = computed(() => brokenText(props.scan.stats?.broken))
</script>

<template>
  <div class="group-cap scap">
    <span>{{ title }}</span>
    <template v-if="sha">
      <a v-hint="'коміт, який сайт прочитав, — на GitHub'" :href="`${scan.repo}/commit/${sha}`" target="_blank" rel="noopener" class="sha"><Icon name="branch" /> {{ short(sha) }}</a>
      <span v-hint="`коміт від ${fmtWhen(scan.head.at)} · сайт прочитав ${fmtWhen(scan.made_at)}`" class="when">{{ fmtWhen(scan.head.at) }}</span>
    </template>
    <span v-if="scan.stale" v-hint="'картки чи правила пошуку змінились після цього читання'" class="when"><Icon name="refresh" /> правила оновились — скан оновиться за годину</span>
    <span class="tip-dock ms-auto" />
  </div>
  <Tip id="code-scan">Сайт сам шукає в репозиторії те, що просять картки коду
    <ul>
      <li>Читає раз на годину — останній коміт гілки</li>
      <li>Шукає синтаксис: цикли, класи, декоратори…</li>
      <li>Доказ — рядок на коміті: прибереш потім із коду — заявка лишиться</li>
    </ul>
  </Tip>
  <div v-if="broken" class="broken">не вдалося прочитати: {{ broken }} — синтаксична помилка</div>
</template>

<style scoped>
.scap { flex-wrap: wrap; column-gap: .5rem; }
/* the commit and the time are words of the caption, not capitals */
.sha, .when { display: inline-flex; align-items: center; gap: .2rem; font-weight: 400; letter-spacing: 0; text-transform: none; }
.sha { font-family: var(--bs-font-monospace); text-decoration: none; }
.sha:hover { text-decoration: underline; }
.broken { font-size: .76rem; color: var(--act-miss); }
</style>
