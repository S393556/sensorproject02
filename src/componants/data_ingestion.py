import sys
import os
import pandas as pd
import numpy as np
import pymongo import MongoClient
from zipfile import path
from src.constant import *
from exception import CustomException
from src.logger import logging
from src.utils.main_utils import MainUtils
from dataclasses import dataclass


@dataclass
class DataIngetionConfig:
    artifact_folder: str=os.path.join()

class DataIngestion:
    def _init_(self):
        self.DataIngestion_config=DataIngetionConfig()
        self.utils=MainUtils()

def export_collection_as_dataframe(self,collection_name,db_name):
    try:
        MongoClient= MongoClient(MONGO_DB_URL)
        collection=MongoClient[db_name][collection_name]
        df=pd.DataFrame(list(collection.find()))
        if"_id" in df.columns.to_list():
            df=df.drop(columns=['_id'],axis=1)
            df.replace({"nan":np.nan},inplace=True)
            return df
    except Exception as e:
        raise CustomException(e,sys)
    
    def export_data_info_feature_store_file_path(self)->pd.DataFrame:
        try:
            logging.info(f"exporting data from mongo db")
            raw_file_path=self.data_ingestion_config.artifact_folder
            os.mkdir(raw_file_path,exist_ok=True)

            sensor_data=self.export_collection_as_dataframe(
            collection_name=MONGO_COLLECTION,
            db_name=MONGO_DATABASE_NAME  
            )

            logging.info(f"saving exported data into features store file path:{raw_file_path}")

            feature_store_file_path=os.path.join(raw_file_path,'wafer_fault.csv')


            sensor_data.to_csv(feature_store_file_path,index=False)
            return feature_store_file_path
        except Exception as e:
           raise CustomException(e,sys)
        
        
        def initiate_data_ingestion(self)->path:
            logging.info(" Enter initiated_data_ingestion method of data_injestion class")
            
            try:
                feature_store_file_path

                logging.info("got the data from mongo db")

                logging.info("exited initiate_data_ingestion method of data ingestion class")

                return feature_store_file_path
            except Exception as e:
                raise CustomException(e,sys)







