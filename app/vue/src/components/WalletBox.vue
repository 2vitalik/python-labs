<script setup>
import { computed } from 'vue'

import { vHint } from '@core/hint.js'
import { COIN_NAMES, COIN_ORDER, COINS } from '../catalog.js'
import { allOf, woodOf } from '../grade.js'

// the wallet (T284 §4, T423): a line per kind of coin — claimed (what the student described, not checked yet) and accepted
// (the teacher's check) — and their sum in ☘️. The cards asked for are claimed too: their line says how much waits for the card
const props = defineProps({ coins: Object })
const mine = computed(() => allOf(props.coins))
const rows = computed(() => COIN_ORDER.filter((c) => mine.value[c] || props.coins?.accepted?.[c]))
const sum = computed(() => ({ claimed: woodOf(mine.value), accepted: woodOf(props.coins?.accepted), asked: woodOf(props.coins?.asked) }))
const fmt = (n) => (n ? String(+n.toFixed(1)).replace('.', ',') : '—')
const CLAIMED = 'Усе, що описано в грі, разом із картками за запитом. Ще не перевірене: дублі, заглушки й те, чого нема в коді чи в демці, не зарахуються'
const ACCEPTED = 'Перевірено викладачем'
</script>

<template>
  <div class="group-box wallet-box">
    <div class="group-cap">Гаманець</div>
    <table v-if="rows.length" class="wallet">
      <thead><tr><th>монетки</th><th v-hint="CLAIMED" class="more">заявлено</th><th v-hint="ACCEPTED" class="more">зараховано</th></tr></thead>
      <tbody>
        <tr v-for="c in rows" :key="c"><td>{{ COINS[c] }} {{ COIN_NAMES[c] }}</td><td>{{ fmt(mine[c]) }}</td><td class="ok">{{ fmt(coins.accepted?.[c]) }}</td></tr>
      </tbody>
      <tfoot>
        <tr><td>разом у ☘️</td><td>{{ fmt(sum.claimed) }}</td><td class="ok">{{ fmt(sum.accepted) }}</td></tr>
        <tr v-if="sum.asked" class="asked">
          <td v-hint="'Картки поза основою каталогу: студент пояснює реченням, що саме в грі це робить. Рахуються як заявлені; зарахує викладач — запит або картку всім'" colspan="3">з них за запитом · {{ fmt(sum.asked) }} ☘️ — чекає викладача</td>
        </tr>
      </tfoot>
    </table>
    <p v-else class="empty">Поки порожньо: монетки зʼявляться, щойно опишеш сутності, правила й вікна та заявиш картки з тем лаб</p>
    <p class="words"><b>заявлено</b> — описане в грі, ще не перевірене<br><b>зараховано</b> — перевірене викладачем</p>
    <p class="foot">кожна наступна монетка вдвічі дорожча:<br>🌳 = 2 ☘️ · 🥉 = 4 · 🥈 = 8 · 🥇 = 16 · 👑 = 32</p>
  </div>
</template>

<style scoped>
.wallet-box { display: flex; flex-direction: column; }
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
.words { margin: .4rem 0 0; font-size: .7rem; line-height: 1.35; color: var(--bs-secondary-color); }
.words b { font-weight: 600; color: var(--bs-body-color); }
/* the prices sit at the box's foot: the box is as tall as the grade's beside it */
.foot { margin: auto 0 0; padding-top: .45rem; font-size: .7rem; line-height: 1.45; color: var(--bs-secondary-color); }
</style>
