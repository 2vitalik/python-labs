// back.js — once per site after a rollback to the code before 22.12.2026. That code answers 500 where it meets what only the new one knows:
//   a field of type `link` or `look` — the whole «Звід»; an answer line of a message not counted yet (ods) — «Вхідні» and that student's «Моя лаба».
// A link becomes a text (its values stay), a composite cell goes aside to `fields_look` (it keeps no values), a waiting line is set aside.
// Nothing is lost: forth.js puts all three back once the new code is there again. Without GO=1 only says what it would do.
const site = process.env.MONGO_URI ? connect(process.env.MONGO_URI).getSiblingDB(process.env.DB_NAME) : db, go = process.env.GO === '1'
const links = site.fields.countDocuments({ type: 'link' }), looks = site.fields.find({ type: 'look' }).toArray()
const wait = { kind: 'line', version: '', skip: false }, lines = site.forwards.countDocuments(wait)
print(`${site.getName()}: полів-посилань ${links}, складених клітинок ${looks.length}, рядків чекає ${lines}` + (go ? '' : ' — сухий прогін, нічого не змінено'))
if (go) {
  site.fields.updateMany({ type: 'link' }, { $set: { type: 'text', was_link: true } })
  for (const f of looks) { site.fields_look.replaceOne({ _id: f._id }, f, { upsert: true }); site.fields.deleteOne({ _id: f._id }) }
  site.forwards.updateMany(wait, { $set: { skip: true, was_waiting: true } })
  print(`готово: незнайомого старому коду лишилось ${site.fields.countDocuments({ type: { $in: ['link', 'look'] } }) + site.forwards.countDocuments(wait)}`)
}
