import pathway as pw

schema = pw.schema_from_types(
    truck_id=str,
    fuel=float,
    speed=float,
    temp=float
)

table = pw.io.python.read(
    schema=schema,
    generator=lambda: []   # replace later with real generator
)

alerts = table.filter(
    lambda r: r.fuel > 80 or r.temp > 70
)

pw.io.print(alerts)