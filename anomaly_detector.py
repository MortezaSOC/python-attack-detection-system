from data_loader import DataLoader
from base_detector import BaseDetector
class AnomalyDetector(BaseDetector):
    def analyze_user_activity(self):
        return self.data["username"].value_counts()
    def analyze_device_changes(self):
        return self.data["device"].value_counts()
    def get_anoumalous_users(self):
        data_f=self.data[self.data["status"]=="failed"]["username"].value_counts()
        return data_f[data_f>=self.thershold]
    def detect(self):
        alert=[]
        users=self.get_anoumalous_users().head(1).to_dict()
        for username,count_ in users.items():
            alert_d={"alert_type":"Anomalous_User","username":username,
                       "source_ip":None,"timestamp":None,
                       "severity":"HIGH","description":count_}
        alert.append(self.generate_alert(alert_d))
        return alert
    
    
