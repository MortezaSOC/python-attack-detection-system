class BaseDetector:
    def __init__(self,detector_name,data,thershold):
        self.data=data
        self.detector_name=detector_name
        self.thershold=thershold
    def generate_alert(self,alert_data):
        return {
            "detector":self.detector_name,"alert_type":alert_data.get("alert_type",None),
            "username":alert_data.get("username",None),
            "source_ip":alert_data.get("source_ip",None),
            "timestamp":alert_data.get("timestamp",None),
            "severity":alert_data.get("severity",None),
            "description":alert_data.get("description",None)}
    def get_detection_summary(self):
        return{"count_alert_found":0,
            "name":self.detector_name,
            "count_by_severity":{}}
    def detect(self):
        pass
        
        