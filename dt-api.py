from fastapi import FastAPI
from aegean_dt import Aircraft_Maintenance_DT as DigitalTwin
from UniMaaSDT.sensors import JSONSensor as Sensor # to be replaced with actual DMS-VO sensor 



sensor = Sensor("fleet_clock_sensor",filename="data/fleet_sensor.json" ) #replace with vale from .env
dt = DigitalTwin(sensor)
app = FastAPI()

@app.post('/validate')
def read_item(payload: dict):
    const = payload["constraints"]
    schd = {"Schedule":payload["schedule"]}
    res = dt.validate(schd,const)

    return res
@app.post('/simulate')
def read_item(payload: dict):
    data = payload["data"]
    schd = {"Schedule":payload["schedule"]}
    res = dt.validate(schd,data)

    return res