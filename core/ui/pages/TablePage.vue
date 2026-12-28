<script setup>
import { onMounted } from 'vue'

import CopyNicks from '../components/CopyNicks.vue'
import Crumbs from '../components/Crumbs.vue'
import TableGrid from '../components/TableGrid.vue'
import TableScope from '../components/TableScope.vue'
import TableSetup from '../components/TableSetup.vue'
import TableTests from '../components/TableTests.vue'
import ViewHead from '../components/ViewHead.vue'
import ViewNotice from '../components/ViewNotice.vue'
import ViewPeekBar from '../components/ViewPeekBar.vue'
import ViewSide from '../components/ViewSide.vue'
import ViewTabs from '../components/ViewTabs.vue'
import ViewTrail from '../components/ViewTrail.vue'
import { createTable } from '../tableCtx.js'
import { useFocus } from '../tableFocus.js'
import { useTableKeys } from '../tableKeys.js'
import { useTitle } from '../title.js'
import { homeView, load, store } from '../viewStore.js'
import { useViewWork } from '../viewWork.js'

// the table of students (T240, T315, T460): one page, many views. The state lives in the URL, tableCtx.js reads it for every
// part: the tabs of views and their tree at the side, the head of the one open, the line that says how it is set, the row of
// steps, the grid. «Лише таблиця» (T510) leaves the tabs, the setup line and the grid: what else is needed moves into those two.
// `V` walks the tree of views, `F` flips «лише таблиця» (tableKeys.js)
const t = createTable()
const focus = useFocus()
useTableKeys(t)
useTitle(() => t.view && `Звід · ${t.view.title}`)
useViewWork(() => (t.view && !t.peek ? t.slug : ''))
onMounted(load)
</script>

<template>
  <div>
    <Crumbs v-if="!focus" :items="[['/students', 'Студенти'], 'Звід']" />
    <div v-if="store.error" class="alert alert-danger">{{ store.error }}</div>
    <template v-if="t.data">
      <ViewTabs />
      <div class="tpage" :class="{ sided: t.ui.side }">
        <ViewSide v-if="t.ui.side" />
        <div v-if="t.view" class="tpage-main">
          <ViewPeekBar v-if="focus" class="mb-2" />
          <ViewHead v-else />
          <div class="setrow">
            <TableSetup class="words mb-0" />
            <TableScope class="small" />  <!-- the groups every view is narrowed to -->
            <CopyNicks :people="t.rows" />  <!-- whoever the filters left: to call them in a chat -->
            <TableTests class="small" />
          </div>
          <ViewTrail v-if="!focus" />
          <TableGrid />
        </div>
        <p v-else class="text-secondary tpage-main">Виду «{{ t.slug }}» нема.
          <RouterLink v-if="homeView()" :to="{ query: { view: homeView().slug } }">Відкрити «{{ homeView().title }}»</RouterLink>
        </p>
      </div>
      <ViewNotice />
    </template>
  </div>
</template>

<style scoped>
.tpage { display: grid; grid-template-columns: minmax(0, 1fr); gap: 0 1rem; align-items: start; }
.tpage.sided { grid-template-columns: 17rem minmax(0, 1fr); }
.tpage-main { min-width: 0; }
.setrow { display: flex; flex-wrap: wrap; align-items: center; gap: .35rem .5rem; margin-bottom: .5rem; }
.setrow > .words { flex: 1 1 100%; }
/* a laptop: one line, the words of the setup give their room to what stands after them — down to 26.5rem, narrower they would
   lie over it: with no room even for that what does not fit goes under */
@media (min-width: 992px) { .setrow > .words { flex-basis: 26.5rem; } .setrow > :not(.words) { flex-shrink: 0; } }
@media (max-width: 900px) { .tpage.sided { grid-template-columns: minmax(0, 1fr); } }
</style>
