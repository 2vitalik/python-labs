import { registerHooks } from 'node:module'
import { resolve as join } from 'node:path'
import { pathToFileURL } from 'node:url'

// a site's site.js in Node (T470 §3), as Vite serves it to the browser: @core/ → core/ui/, the packages core imports — from
// the site's own node_modules, components and styles — empty; of the browser — what modules touch as they load: a
// localStorage that keeps nothing (app's catalog.js), a document that hears nothing (core's user.js, through ods's pagePlace.js)
const UI = join(import.meta.dirname, '..')
const STUB = 'data:text/javascript,export default {}'
let home = ''
export const siteHome = (dir) => { home = pathToFileURL(join(dir, 'package.json')).href }  // the site's front: app/vue

registerHooks({
  resolve(spec, ctx, next) {
    if (/\.(vue|css)$/.test(spec)) return { url: STUB, shortCircuit: true }
    if (spec.startsWith('@core/')) return next(pathToFileURL(join(UI, spec.slice(6))).href, ctx)
    try {
      return next(spec, ctx)
    } catch (e) {
      if (!home || /^[./]|^[a-z]+:/.test(spec)) throw e
      return next(spec, { ...ctx, parentURL: home })  // core/ui has no node_modules: Vite dedupes them to the site's
    }
  },
})
Object.defineProperty(globalThis, 'localStorage', { value: { getItem: () => null, setItem() {}, removeItem() {} }, configurable: true })
globalThis.document ??= { addEventListener() {}, createElement: () => ({}), hidden: true }  // createElement: Vue's runtime-dom at load
