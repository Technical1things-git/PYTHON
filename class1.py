import requests
import json
import pandas as pd


class API:
    def __init__(self, x):
        self.x = x
        self.api_url = "https://api.api-ninjas.com/v1/randomuser"
        self.key = "QblraicMRY/k8pgsBeHl/g==Lyz2t5KFCIcFLgp4"

    def get_random_user(self):
        response = requests.get(self.api_url, headers={"X-Api-Key": self.key})
        if response.status_code == requests.codes.ok:
            return response.json()
        else:
            return {"error": response.status_code, "message": response.text}
            return None

    def make_dataframe(self, list_):
        return pd.DataFrame(list_)
    
    def make_excel(self, df=None, path=None):
        df.to_excel(path)
        print(f"saved: {path}")

    def main():
        obj = API()
        Data_count = 20
        excel_path = "random_user_data.xlsx"
        list_ = []

        for i in range(Data_count):
            print(f"Fetching data {a} time respomse")
            res = obj.get_response()
            res_json = json.dumps(res)
            list_.append(res_json)

        df = obj.make_dataframe(list_=list_)
        obj.make_excel(df=df, excel_path=excel_path)

    main()

