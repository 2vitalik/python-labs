<script setup>
import { useDragSort } from '../dragSort.js'
import { useTable } from '../tableCtx.js'
import { NAME } from '../tableViews.js'
import BrickSave from './BrickSave.vue'
import BrickShelf from './BrickShelf.vue'
import BrickTies from './BrickTies.vue'
import ColCatalog from './ColCatalog.vue'
import Icon from './Icon.vue'
import SetupName from './SetupName.vue'
import SetupRow from './SetupRow.vue'

// the panel «Колонки» (T315 §3, T460 §2): on the left the columns the view shows — dragged into order, ✕ hides one,
// «Студент» with its switch «прилипає»; on the right the catalog of all there are. Over the shown ones the ready sets of
// columns and those named, under them — the columns saved as a brick (T474)
const t = useTable()
const drag = useDragSort((from, to) => t.move(t.shown[from.i].id, t.shown[to.i]?.id || ''))
</script>

<template>
  <div class="scols">
    <div class="scols-shown">
      <BrickShelf kind="cols" narrow />
      <BrickTies kind="cols" />
      <div class="group-cap">Показані · {{ t.shown.length }}</div>
      <div class="scols-list">
        <SetupRow v-for="(c, i) in t.shown" :key="c.key" v-bind="drag.item(i)" off="Сховати" @off="t.hide(c.id)">
          <SetupName :col="c" class="flex-grow-1" />
          <label v-if="c.key === NAME" class="stick" :class="{ on: t.state.stick }"
                 :title="t.state.stick ? 'Прилипає зліва, коли таблицю гортають убік — клік: не прилипати' : 'Не прилипає — клік: лишатись зліва, коли таблицю гортають убік'">
            <Icon name="pin" /> прилипає
            <span class="form-check form-switch m-0 p-0"><input class="form-check-input m-0" type="checkbox" role="switch" :checked="t.state.stick"
                                                                @change="t.setStick($event.target.checked)"></span></label>
        </SetupRow>
        <div v-if="!t.shown.length" class="small text-secondary">Нічого — увімкни колонки в каталозі</div>
      </div>
      <BrickSave kind="cols" class="scols-foot" />
    </div>
    <ColCatalog />
  </div>
</template>

<style scoped>
.scols { display: grid; grid-template-columns: minmax(0, 17rem) minmax(0, 1fr); gap: 1rem; }
.scols-shown { min-width: 0; }
.scols-list { max-height: min(62vh - 12rem, 33rem); overflow-y: auto; font-size: .82rem; }  /* the ready ones above take their part of the height */
.scols-foot { margin-top: .5rem; padding-top: .45rem; border-top: 1px solid var(--bs-border-color-translucent); }
.stick { display: inline-flex; flex-shrink: 0; align-items: center; gap: .25rem; margin: 0; color: var(--bs-secondary-color); font-size: .72rem; cursor: pointer; }
.stick.on { color: var(--bs-body-color); }
.stick .form-switch { min-height: 0; font-size: .8rem; }
@media (max-width: 720px) { .scols { grid-template-columns: minmax(0, 1fr); } }
</style>
