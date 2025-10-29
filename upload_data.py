from pymongo import MongoClient
import pandas as pd
import json

uri = "mongodb+srv://sonudon1:12345@cluster0.n6ttw7t.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(uri)
db = client['pwskills']
collection = db['waferfault']

df=pd.read_csv("wafer.csv")
df=df.drop("Unnamed: 0",axis=1)

json_record = json.loads(df.T.to_json(orient='records'))
client['pwskills']['waferfault'].insert_many(json_record)