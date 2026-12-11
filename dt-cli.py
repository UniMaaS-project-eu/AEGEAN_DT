from aegean_dt import Aircraft_Maintenance_DT as DigitalTwin
from UniMaaSDT.sensors import JSONSensor as Sensor # to be replaced with actual DMS-VO sensor 
import argparse,json

parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest='process',help='DT execution process')
parser.add_argument('-s','--schedule',help='Fleet level schedule file (json)',required=True)
validate = subparsers.add_parser("validate")
simulate = subparsers.add_parser("simulate")
validate.add_argument('--sensor',help="sensor file name (json)",default="data/fleet_sensor.json")
validate.add_argument('-c','--constraints',help="constraints file (json)",required=True)

simulate.add_argument('-d','--data', help='Initial data file (json)',required=True)

#parser.add_argument('-i','--int', help='this item is an int',type=int)
#parser.add_argument('-f','--filename', help='input data',required=True)
#parser.add_argument('-v','--verbosity', help='increase output verbosity',action='store_true')
args = parser.parse_args()

sensor = Sensor("fleet_clock_sensor",filename=args.sensor if "sensor" in args else "" )
dt = DigitalTwin(sensor)
if args.process == "simulate":
    data = json.load(open(args.data,'r'))
    schd = json.load(open(args.schedule,'r'))
    res = dt.simulate(schd,data)
    print(res["result"])
    exit(res["status"])
if args.process == "validate":
    const = json.load(open(args.constraints,'r'))
    schd = json.load(open(args.schedule,'r'))
    res = dt.validate(schd,const)
    print(res["result"])
    exit(res["status"])

