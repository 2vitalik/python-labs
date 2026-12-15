<script setup>
import { computed } from 'vue'

import Tip from '@core/components/Tip.vue'
import { vHint } from '@core/hint.js'
import { COIN_NAMES, COIN_ORDER, COINS } from '../catalog.js'
import { allOf, woodOf } from '../grade.js'

// the wallet (T284 §4, T423, T425): a line per kind of coin — claimed (what the student described, not checked yet) and
// checked (by the teacher and the AI) — and their sum in ☘️. The cards asked for are claimed too: their line says how much
// waits for the teacher, the own cards (T443) a line of their own — their price is a guess. What the columns mean and the
// prices — behind «ⓘ», as tall as its rows, not as the grade beside it
const props = defineProps({ coins: Object })
const mine = computed(() => allOf(props.coins))
const rows = computed(() => COIN_ORDER.filter((c) => mine.value[c] || props.coins?.accepted?.[c]))
const sum = computed(() => {
  const idea = woodOf(props.coins?.idea)
  return { claimed: woodOf(mine.value), accepted: woodOf(props.coins?.accepted), asked: woodOf(props.coins?.asked) - idea, idea }
})
const fmt = (n) => (n ? String(+n.toFixed(1)).replace('.', ',') : '—')
const CLAIMED = { title: 'Заявлено', text: 'описане в грі, ще не перевірене\n🔍 дублі, заглушки й те, чого нема в коді чи демці, не зарахуються\n🙋 картки «за запитом» і 💡 свої — теж тут' }
const CHECKED = { title: 'Перевірено', text: 'викладачем і ШІ\n⏳ прочерк — ще не перевірено: перевірка буде згодом' }
const ASKED = 'Картки поза основою каталогу: студент пояснює реченням, що саме в грі це робить. Рахуються як заявлені; зарахує викладач — запит або картку всім'
const IDEA = 'Картки, яких у каталозі нема: назва, речення й ціна — студентові. Рахуються як заявлені; викладач перевірить ціну, зарахує, перенесе на картку каталогу чи покладе в каталог'
</script>

<template>
  <div class="group-box wallet-box" data-dock>
    <div class="group-cap">Гаманець<span class="tip-dock" /></div>
    <table v-if="rows.length" class="wallet">
      <thead><tr><th>монетки</th><th v-hint="CLAIMED" class="more" tabindex="0">заявлено</th><th v-hint="CHECKED" class="more" tabindex="0">перевірено</th></tr></thead>
      <tbody>
        <tr v-for="c in rows" :key="c"><td>{{ COINS[c] }} {{ COIN_NAMES[c] }}</td><td>{{ fmt(mine[c]) }}</td><td class="ok">{{ fmt(coins.accepted?.[c]) }}</td></tr>
      </tbody>
      <tfoot>
        <tr><td>разом у ☘️</td><td>{{ fmt(sum.claimed) }}</td><td class="ok">{{ fmt(sum.accepted) }}</td></tr>
        <tr v-if="sum.asked > 0.05" class="asked">
          <td v-hint="ASKED" colspan="3">з них за запитом · {{ fmt(sum.asked) }} ☘️ — чекає викладача</td>
        </tr>
        <tr v-if="sum.idea" class="asked">
          <td v-hint="IDEA" colspan="3">з них свої картки · {{ fmt(sum.idea) }} ☘️ — ціна попередня</td>
        </tr>
      </tfoot>
    </table>
    <p v-else class="empty">Поки порожньо: монетки зʼявляться, щойно опишеш сутності, правила й вікна та заявиш картки з тем лаб</p>
    <Tip id="wallet-how" folded>
      <ul>
        <li><b>заявлено</b> — описане в грі, ще не перевірене</li>
        <li><b>перевірено</b> — викладачем і ШІ; прочерк — перевірка буде згодом</li>
        <li>кожна наступна монетка вдвічі дорожча: 🌳 = 2 ☘️ · 🥉 = 4 · 🥈 = 8 · 🥇 = 16 · 👑 = 32</li>
      </ul>
    </Tip>
  </div>
</template>

<style scoped>
.wallet { width: 100%; font-size: .8rem; font-variant-numeric: tabular-nums; }
.wallet th { padding: 0 0 .15rem .9rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); text-align: end; }
.wallet th:first-child, .wallet td:first-child { padding-left: 0; text-align: start; }
.wallet td { padding: .05rem 0 .05rem .9rem; text-align: end; }
.wallet tbody tr + tr td { border-top: 1px dotted var(--bs-border-color); }
.wallet tfoot td { border-top: 1px solid var(--bs-border-color); font-weight: 600; }
.wallet .ok { color: var(--bs-success-text-emphasis); }
.wallet .asked td { border-top: 0; font-weight: 400; font-size: .72rem; color: var(--bs-secondary-color); text-align: start; }
.more { cursor: help; text-decoration: underline dotted; text-underline-offset: 3px; }
.empty { margin: .2rem 0 0; font-size: .78rem; color: var(--bs-secondary-color); }
.wallet-box :deep(.tipbox) { margin-top: .4rem; }
</style>
