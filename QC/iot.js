db.readings.bulkWrite([
    {
        insertOne: {
            document: {
                sensor_id: "S-01",
                machine: "Press-A",
                ts: ISODate("2026-12-15T08:05:00Z"),
                temp_c: 68.2,
                humidity: 41
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-01",
                machine: "Press-A",
                ts: ISODate("2026-12-15T08:35:00Z"),
                temp_c: 74.9,
                humidity: 43
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-01",
                machine: "Press-A",
                ts: ISODate("2026-12-15T09:10:00Z"),
                temp_c: 82.5,
                humidity: 45
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-02",
                machine: "Lathe-B",
                ts: ISODate("2026-12-15T08:15:00Z"),
                temp_c: 55.0,
                humidity: 60
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-02",
                machine: "Lathe-B",
                ts: ISODate("2026-12-15T08:45:00Z"),
                temp_c: 57.4,
                humidity: 72
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-02",
                machine: "Lathe-B",
                ts: ISODate("2026-12-15T09:20:00Z"),
                temp_c: 56.1,
                humidity: 75
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-03",
                machine: "Oven-C",
                ts: ISODate("2026-12-15T08:00:00Z"),
                temp_c: 180.0,
                humidity: 10
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-03",
                machine: "Oven-C",
                ts: ISODate("2026-12-15T09:00:00Z"),
                temp_c: 212.4,
                humidity: 9
            }
        }
    },
    {
        insertOne: {
            document: {
                sensor_id: "S-03",
                machine: "Oven-C",
                ts: ISODate("2026-12-15T09:30:00Z"),
                temp_c: null,
                humidity: 9
            }
        }
    }
]);


db.thresholds.insertMany([
    {
        machine: "Press-A",
        max_temp: 80,
        max_humidity: 70
    },
    {
        machine: "Lathe-B",
        max_temp: 70,
        max_humidity: 70
    },
    {
        machine: "Oven-C",
        max_temp: 200,
        max_humidity: 30
    }
]);





db.readings.createIndex({
      sensor_id: 1,
    	ts: -1
})
sensor_id_1_ts_-1





1

db.readings.aggregate([
    {
        $sort: {
            sensor_id: 1,
            ts: -1
        }
    },
    {
        $group: {
            _id: "$sensor_id",
            latest_reading: {
                $first: "$$ROOT"
            }
        }
    }
]);
