from alert_manager import AlertManager as al
import pandas as pd
import json 
class ReportGenerator:
    def __init__(self,input_data,output_data):
        self.input_data=al(input_data)
        self.output_data=output_data
    def generate_report(self):
        alerts=self.input_data.get_alert_statistice()
        return {
            "total_alerts":len(self.input_data.sort_value()),
            "critical_alerts":alerts.get("CRITICAL",None),
            "high_alerts":alerts.get("HIGH",None),
            "medium_alerts":alerts.get("MEDIUM",None),
            "low_alerts":alerts.get("LOW",None),
            "sort_values":self.input_data.sort_value()}
    def get_alert_summary(self):
        alerts=self.input_data.get_alert_statistice()
        return{
            "total_alerts":len(self.input_data.sort_value()),
                        "critical_alerts":alerts.get("CRITICAL",0),
                        "high_alerts":alerts.get("HIGH",0),
                        "medium_alerts":alerts.get("MEDIUM",0),
                        "low_alerts":alerts.get("LOW",0),
        }
    def get_severity_report(self):
        sort_alerts=self.input_data.sort_value()
        result={}
        for i in sort_alerts:
            result.setdefault(i["severity"],[])
            result[i["severity"]].append(i)
        return result
    def export_json(self):
        gr=self.generate_report()
        if not self.output_data.endswith(".json"):
            raise ValueError(f"file should be a json file not:{self.output_data}")
        try:
            with open(self.output_data,"w") as f:
                data=json.dump(gr,f,indent=4)
        except FileNotFoundError:
            print(f"file not found this path:{self.output_data}")
            return data
        except PermissionError:
            print("file is denied to access or file is open")
            return data
        return "file successfully save in json file"
    def export_csv(self):
        gr=self.get_alert_summary()
        if not self.output_data.endswith(".csv"):
            raise ValueError(f"file should be a csv file not:{self.output_data}")
        try:
            result={k:[v] for k,v in gr.items()}
            report=pd.DataFrame(result).to_csv(self.output_data,index=False)
        except FileNotFoundError:
            print(f"file not found this path:{self.output_data}")
            return pd.DataFrame()
        except PermissionError:
            print("file is denied to access or file is open")
            return pd.DataFrame()
        return "file successfully save in json file"
        
                
        
        
