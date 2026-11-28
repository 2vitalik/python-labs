<script setup>
import { computed } from 'vue'

// a rule word's picture from its line in wordPics.js (T419): frames «було | стало» with ▸ between, a frame's rows split by
// «/», one sign — one cell: . empty · # wall · A the one the rule is about (blue circle) · B the other (amber square) ·
// C a third (green diamond) · a b c the same dashed: was here, gone · @ A on B's cell · * a marked cell · ~ a hidden cell ·
// S — A in a state (violet ring) · X — A under attack (red ring) · ○ a cell within reach (blue tint) ·
// → ← ↑ ↓ a step · ⇢ ⇠ ⇡ ⇣ looks · ✶ a hit · ✕ no · ✓ yes · ? a check · anything else (a digit, ♥ ★ %, an emoji) — text.
// A frame with none of the cells and drawn signs above is a plain sign, no grid. `size` — the box's height in rem; a cell
// is half of it at most, so a one-row scene is as tall as a three-row one is wide
const props = defineProps({ spec: String, size: { type: Number, default: 2.6 } })
const U = 10, GAP = 8
const seg = new Intl.Segmenter('uk', { granularity: 'grapheme' })
const signs = (s) => [...seg.segment(s)].map((x) => x.segment)
const wide = (ch) => (/\p{Extended_Pictographic}/u.test(ch) ? 9.5 : 6)
const TURN = { '→': 0, '↓': 90, '←': 180, '↑': 270, '⇢': 0, '⇣': 90, '⇠': 180, '⇡': 270 }
const TILED = '.ABCabc@SX'

const pic = computed(() => {
  const frames = []
  let x = 0
  for (const f of (props.spec || '…').split('|')) {
    if (frames.length) x += GAP
    const grid = /[.#ABCabc@*~○SX✶✕✓→←↑↓⇢⇠⇡⇣]/.test(f)
    const rows = grid ? f.split('/').map(signs) : null
    const w = grid ? Math.max(...rows.map((r) => r.length)) * U : Math.max(U, signs(f).reduce((n, c) => n + wide(c), 0))
    frames.push({ text: grid ? null : f, rows, x, w, h: grid ? rows.length * U : U })
    x += w
  }
  const H = Math.max(U, ...frames.map((f) => f.h))
  for (const f of frames) f.y = (H - f.h) / 2
  return { frames, W: x, H }
})
// a lone sign (🏆, ♥=0) may take more of the box than a scene's cell
const tall = computed(() => Math.min(props.size, (pic.value.H / U) * props.size * (pic.value.frames.every((f) => f.text) ? 0.7 : 0.5)))
const cells = (f) => f.rows.flatMap((r, i) => r.map((ch, j) => ({ ch, x: f.x + j * U, y: f.y + i * U, k: `${i}.${j}` })))
</script>

<template>
  <span class="wbox" :style="{ height: `${size}rem` }">
  <svg class="wpic" :viewBox="`0 0 ${pic.W} ${pic.H}`" :style="{ height: `${tall}rem`, width: `${(tall * pic.W) / pic.H}rem` }" aria-hidden="true">
    <template v-for="(f, n) in pic.frames" :key="n">
      <path v-if="n" class="next" :d="`M${f.x - GAP / 2 - 1.6} ${pic.H / 2 - 2.2}l3.2 2.2l-3.2 2.2z`" />
      <text v-if="f.text" :x="f.x + f.w / 2" :y="pic.H / 2" class="tx big" :class="{ red: f.text.includes('♥') }">{{ f.text }}</text>
      <g v-for="c in f.rows ? cells(f) : []" :key="c.k" :transform="`translate(${c.x} ${c.y})`">
        <rect v-if="TILED.includes(c.ch)" class="bg" x=".6" y=".6" width="8.8" height="8.8" rx="1.4" />
        <rect v-if="'#*~○'.includes(c.ch)" :class="{ '#': 'wall', '*': 'mk', '~': 'fog', '○': 'near' }[c.ch]" x=".6" y=".6" width="8.8" height="8.8" rx="1.2" />
        <circle v-if="'SX'.includes(c.ch)" :class="c.ch === 'S' ? 'ring' : 'aim'" cx="5" cy="5" r="4.4" />
        <circle v-if="'AaSX'.includes(c.ch)" class="ea" :class="{ ghost: c.ch === 'a' }" cx="5" cy="5" r="3" />
        <rect v-else-if="'Bb@'.includes(c.ch)" class="eb" :class="{ ghost: c.ch === 'b' }" x="1.7" y="1.7" width="6.6" height="6.6" rx=".8" />
        <polygon v-else-if="'Cc'.includes(c.ch)" class="ec" :class="{ ghost: c.ch === 'c' }" points="5,1.2 8.8,5 5,8.8 1.2,5" />
        <path v-else-if="c.ch in TURN" :class="'⇢⇠⇡⇣'.includes(c.ch) ? 'look' : 'step'" :transform="`rotate(${TURN[c.ch]} 5 5)`" d="M1.6 5H8.2M5.6 2.4L8.2 5L5.6 7.6" />
        <polygon v-else-if="c.ch === '✶'" class="hit" points="5,.8 6.2,3.6 9.2,3 7,5 9.2,7 6.2,6.4 5,9.2 3.8,6.4 .8,7 3,5 .8,3 3.8,3.6" />
        <path v-else-if="c.ch === '✕'" class="no" d="M2.6 2.6L7.4 7.4M7.4 2.6L2.6 7.4" />
        <path v-else-if="c.ch === '✓'" class="yes" d="M2 5.4L4.2 7.6L8 2.8" />
        <text v-else-if="!'.#*~○'.includes(c.ch)" x="5" y="5" class="tx" :class="{ q: c.ch === '?', red: c.ch === '♥' }">{{ c.ch }}</text>
        <circle v-if="c.ch === '@'" class="ea" cx="5" cy="5" r="2.3" />
      </g>
    </template>
  </svg>
  </span>
</template>

<style scoped>
.wbox { display: flex; align-items: center; justify-content: center; max-width: 100%; }
.wpic { display: block; max-width: 100%; overflow: visible; }
.bg { fill: var(--bs-tertiary-bg); stroke: var(--bs-border-color); stroke-width: .5; }
.wall { fill: var(--bs-gray-600); }
.mk { fill: var(--bs-pink); opacity: .7; }
.fog { fill: var(--bs-gray-500); stroke: var(--bs-gray-600); stroke-width: .5; stroke-dasharray: 1 1; }
.ea { fill: #2f7ae5; stroke: #1b57b0; stroke-width: .5; }
.eb { fill: #f2a516; stroke: #b0730a; stroke-width: .5; }
.ec { fill: #2fa560; stroke: #1d7a43; stroke-width: .5; }
.ghost { fill: none; stroke-width: .7; stroke-dasharray: 1.2 1; opacity: .75; }
.step, .look, .no, .yes { fill: none; stroke-width: 1.2; stroke-linecap: round; stroke-linejoin: round; }
.step { stroke: var(--bs-body-color); }
.look { stroke: #2f7ae5; stroke-dasharray: 1.4 1.1; }
.no { stroke: var(--bs-danger); stroke-width: 1.5; }
.yes { stroke: var(--bs-success); stroke-width: 1.5; }
.hit { fill: var(--bs-danger); }
.next { fill: var(--bs-secondary-color); opacity: .7; }
.tx { fill: var(--bs-body-color); font-size: 7px; font-weight: 600; text-anchor: middle; dominant-baseline: central; }
.tx.big { font-size: 8px; }
.tx.q { fill: var(--bs-secondary-color); }
.tx.red { fill: var(--bs-danger); }
.near { fill: #2f7ae5; opacity: .22; }
.ring { fill: none; stroke: #9b51e0; stroke-width: 1.1; }
.aim { fill: none; stroke: var(--bs-danger); stroke-width: .9; stroke-dasharray: 1.6 1; }
</style>
