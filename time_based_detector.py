import pandas as pd
from data_loader import DataLoader as dl
from base_detector import BaseDetector as bd
class TimeBsedDetector(bd):
    def analyze_hourly_activity(self):
        data_=self.data
        data_["timestamp"]=pd.to_datetime(data_["timestamp"])
        index=data_.set_index("timestamp").sort_index()
        return index.resample("1h").size()
    def analzye_activity_spikes(self):
        col=self.analyze_hourly_activity()
        return col[col>=self.thershold]
    def get_peak_periodes(self):
        return self.analzye_activity_spikes().idxmax()
    def detect(self):
        alert=[]
        date,hour=str(self.get_peak_periodes()).split(" ")
        alert_d={"alert_type":"Time_Based_Detector","username":None,
                "source_ip":None,"timestamp":hour,"date":date,
                "severity":"HIGH","description":None}
        alert.append(self.generate_alert(alert_d))
        return alert
        
       
        
       
    
       
    
