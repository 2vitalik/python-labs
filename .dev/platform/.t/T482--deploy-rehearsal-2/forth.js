// forth.js — the new code is back on the site: undoes back.js. Without GO=1 only says what it would do.
const site = process.env.MONGO_URI ? connect(process.env.MONGO_URI).getSiblingDB(process.env.DB_NAME) : db, go = process.env.GO === '1'
const links = site.fields.countDocuments({ was_link: true }), looks = site.fields_look.find().toArray(), lines = site.forwards.countDocuments({ was_waiting: true })
print(`${site.getName()}: повернути посилань ${links}, складених клітинок ${looks.length}, рядків ${lines}` + (go ? '' : ' — сухий прогін, нічого не змінено'))
if (go) {
  site.fields.updateMany({ was_link: true }, { $set: { type: 'link' }, $unset: { was_link: 1 } })
  for (const f of looks) if (!site.fields.findOne({ key: f.key })) { site.fields.insertOne(f); site.fields_look.deleteOne({ _id: f._id }) }
  site.forwards.updateMany({ was_waiting: true }, { $set: { skip: false }, $unset: { was_waiting: 1 } })
  print(`готово: осторонь лишилось ${site.fields_look.countDocuments()}`)
}
