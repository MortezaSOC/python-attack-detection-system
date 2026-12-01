from data_loader import DataLoader
from base_detector import BaseDetector
class IpDetector(BaseDetector):
    def analyze_ip_frequency(self):
        return self.data["source_ip"].value_counts()
    def analyze_ip_event_types(self):
        result=self.data.groupby(["source_ip","event_type"]).size()
        return result
    def get_suspicious_ips(self):
        count=self.data["source_ip"].value_counts().head(1)
        return count[count>=self.thershold].to_dict()
    def detect(self):
        alert=[]
        suspicious=self.get_suspicious_ips()
        for k,v in suspicious.items():
            event_type=self.analyze_ip_event_types().loc[k].to_dict()
            alert_d={"alert_type":"Ip_Detector","username":None,
                    "source_ip":k,"timestamp":None,
                    "severity":"HIGH","event_types":event_type,
                "description":f"Total_events:{v}|Event_types:{event_type}"}
        alert.append(self.generate_alert(alert_d))
        return alert
            
    
