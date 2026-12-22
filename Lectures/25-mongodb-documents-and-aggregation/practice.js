// mongosh: isolated random collection in a training database
const t = db.getSiblingDB("depi_practice").getCollection("lab_" + new ObjectId().toHexString());
t.insertOne({_id:101,customer_id:1,amount:120,items:[
  {sku:"A",qty:2,price:50},{sku:"B",qty:1,price:20}
]});
printjson(t.findOne({_id:101}));
t.updateOne({_id:101},{$set:{status:"paid"}});
printjson(t.aggregate([
  {$match:{status:"paid"}},
  {$unwind:"$items"},
  {$group:{_id:"$items.sku",sales:{$sum:{$multiply:["$items.qty","$items.price"]}}}},
  {$sort:{_id:1}}
]).toArray()); // A 100, B 20
t.deleteOne({_id:101});
t.drop(); // remove only this run's temporary collection
