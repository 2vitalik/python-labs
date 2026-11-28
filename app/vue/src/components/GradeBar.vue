<script setup>
import { computed } from 'vue'

// the grade on a strip from 50 to 100 (T423): checked — solid, claimed — pale, what the coins give over the defense's
// ceiling — hatched behind the wall: earned, but this way of defending does not let it through
const props = defineProps({ claimed: Number, accepted: Number, cap: Number })
const at = (g) => `${Math.max(0, Math.min(100, ((g - 50) / 50) * 100))}%`
const span = (from, to) => ({ left: at(from), width: `calc(${at(to)} - ${at(from)})` })
const bars = computed(() => {
  const ok = Math.min(props.accepted ?? 50, props.cap), mine = Math.min(props.claimed ?? 50, props.cap)
  return { ok: span(50, ok), mine: span(ok, Math.max(ok, mine)), over: props.claimed > props.cap ? span(props.cap, props.claimed) : null }
})
const wall = computed(() => (props.cap < 100 ? Math.round(props.cap) : null))
const MARKS = [60, 70, 80, 90]
</script>

<template>
  <div class="gbar" aria-hidden="true">
    <div class="track">
      <span class="ok" :style="bars.ok" />
      <span class="mine" :style="bars.mine" />
      <span v-if="bars.over" class="over" :style="bars.over" />
      <span v-if="wall" class="wall" :style="{ left: at(wall) }" />
    </div>
    <div class="marks"><span v-for="m in MARKS" :key="m" :class="{ hit: m === wall }" :style="{ left: at(m) }">{{ m }}</span></div>
  </div>
</template>

<style scoped>
.gbar { margin: .35rem 0 .1rem; }
.track { position: relative; height: .7rem; border-radius: .35rem; background: var(--bs-tertiary-bg); box-shadow: inset 0 0 0 1px var(--bs-border-color); overflow: hidden; }
.track > span { position: absolute; top: 0; bottom: 0; }
.ok { background: var(--bs-success); }
.mine { background: color-mix(in srgb, var(--bs-success) 38%, transparent); }
.over { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--bs-secondary-color) 45%, transparent) 0 3px, transparent 3px 7px); }
.wall { width: 3px; margin-left: -1px; background: var(--bs-danger); }
.marks { position: relative; height: .85rem; font-size: .62rem; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; }
.marks span { position: absolute; top: .1rem; transform: translateX(-50%); }
.marks .hit { color: var(--bs-danger-text-emphasis); font-weight: 600; }
</style>
