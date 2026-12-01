import  pandas as pd
from data_loader import DataLoader
from base_detector import BaseDetector
class BruteForceDetector(BaseDetector):
    def analyze_fialed_attemts(self):
        content=self.data
        content["timestamp"]=pd.to_datetime(content["timestamp"])
        result=content.set_index("timestamp").sort_index()
        event=result[result["status"]=="failed"]
        group=event.groupby(["source_ip","username"]).size()
        return group
    def get_suspicious_ip(self):
        susp_ip=self.analyze_fialed_attemts()
        return susp_ip[susp_ip>=self.thershold]
    def get_target_users(self):
        data_f=self.data[self.data["status"]=="failed"].groupby("username").size()
        return data_f[data_f>=self.thershold]
    def detect(self):
        alerts=[]
        suspicious_ips=self.get_suspicious_ip().to_dict()
        for k,v in suspicious_ips.items():
            source_ip,username=k
        alert_d={"alert_type":"Brute_force","username":username,
            "source_ip":source_ip,"timestamp":None,
            "severity":"HIGH","description":v}
        alerts.append(self.generate_alert(alert_d))
        return alerts
        
        
