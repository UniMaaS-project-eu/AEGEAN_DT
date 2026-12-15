from UniMaaSDT.base_components import DigitalTwin,Model 
from json import dump
from os import makedirs
import subprocess
class FLP_Verification_Model(Model): 
    def validate(self,schedule,data):
        makedirs("data/out", exist_ok=True)
        dump(schedule,open("data/out/flp_schedule.json",'w'))
        dump(data,open("data/out/data.json",'w'))
        res = subprocess.run(["python","dtmodel/ntua_adapter.py","-s","data/out/flp_schedule.json","-d","data/out/data.json","-o","data/out/aegean_dt_out","--tapn","--verify"],capture_output=True,text=True) 
        # if res.returncode == 0:
        
        result=res.stdout
        return res.returncode,result


class Aircraft_Maintenance_DT (DigitalTwin):
    def __init__(self,sensor):
        self.sensor_id = sensor.ID
        super().__init__(FLP_Verification_Model(),sensors=[sensor])
    def generate_sensor_data(self,constraints):
        fleet = self.sensors[self.sensor_id].parse()
        #format json fleet+constraints = res
        res = constraints

        res["fleet"]=fleet
        return res
    def _model_val(self,schedule,data):
        s,r = self.dtmodel.validate(schedule,data)
        return {
            "status":s,
            # "schedule":schedule,
            # "data":data,
            "result":r
        }
    def validate(self,schedule,constraints):
        data = self.generate_sensor_data(constraints=constraints)
        return self._model_val(schedule,data)
    def simulate(self,schedule,data):
        return self._model_val(schedule,data)

        