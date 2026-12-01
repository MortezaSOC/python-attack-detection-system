from brute_force_detector import BruteForceDetector as bfd
import pandas as pd
from ip_detector import IpDetector as id_
from anomaly_detector import AnomalyDetector as ad
from time_based_detector import TimeBsedDetector as tbd
from data_loader import DataLoader
class AlertManager:
    def __init__(self,inputdata):
        self.inputdata=DataLoader(inputdata)
        self.data1=bfd(data=self.inputdata.load_data(),
                       detector_name="Brute_Force",thershold=5)
        self.data2=id_(data=self.inputdata.load_data(),
                       thershold=5,detector_name="IpDetector")
        self.data3=ad(data=self.inputdata.load_data(),
                      thershold=5,detector_name="AnomalyDetector")
        self.data4=tbd(data=self.inputdata.load_data(),
                       thershold=5,detector_name="TimeBasedDetector")
    def add_alert(self):
        return{
            "Brute_force":self.data1.detect(),
            "ip_detector":self.data2.detect(),
            "anomaly_detector":self.data3.detect(),
            "time_based":self.data4.detect()}
    def remove_duplicates(self):
        alert=self.add_alert()
        all_alert=[]
        duplicate_fields=[
            "detector","alert_type","username",
            "source_ip","timestamp"]
        for k,v in alert.items():
            for j in v:
                all_alert.append(j)
        seen=set()
        unique_alert=[]
        for i in all_alert:
            key=tuple(i[field] for field in duplicate_fields)
            if key not in seen:
                seen.add(key)
                unique_alert.append(i)
        return unique_alert
    def sort_value(self):
        alerts=self.remove_duplicates()
        priority={"CRITICAL":4,"HIGH":3,"MEDIUM":2,"LOW":1}
        return sorted(alerts,key=lambda s:priority [s["severity"]])
    def get_alert_statistice(self):
        count_alerts={}
        for i in self.sort_value():
            count_alerts.setdefault(i["severity"],0)
            count_alerts[i["severity"]]+=1
        return count_alerts
    def get_alert_severity(self,severity:str):
        try:
            result=[]
            for alert in self.sort_value():
                if alert["severity"]==severity:
                    result.append(alert)
        except TypeError:
            print(f"{severity} sould be a str ")
            return severity
        else:
            print(f"severity not found:{severity}")
        return result
        
        
