from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential
from azure.ai.ml.entities import AzureBlobDatastore, Data
from azure.ai.ml.constants import AssetTypes
import mltable

class Workspace:
    def __init__(self):
        self.mlClient = None
    
    def connect(self):
        self.mlClient = MLClient.from_config(credential=DefaultAzureCredential(), file_name="workspace_config.json")
        print(f"Connected to workspace: {self.mlClient.workspace_name}")

    def create_blob_datastore(self, name, account_name, container_name):
        blob_datastore = AzureBlobDatastore(
            name=name,
            description = "Datastore pointing to a blob container",
            account_name=account_name,
            container_name=container_name
        )
        self.mlClient.create_or_update(blob_datastore)
        print("Blob datastore created successfully.")

    def create_uri_file_data_asset(self, name, path, version):
        uri_data_asset = Data(
            name=name,
            description="URI file data asset",
            type=AssetTypes.URI_FILE,
            path=path,
            version=version
        )
        self.mlClient.data.create_or_update(uri_data_asset)
        print("Data asset created successfully.")

    def create_uri_folder_data_asset(self, name, path, version):
        uri_data_asset = Data(
            name=name,
            description="URI folder data asset",
            type=AssetTypes.URI_FOLDER,
            path=path,
            version=version
        )
        self.mlClient.data.create_or_update(uri_data_asset)
        print("Data asset created successfully.")

    def create_mltable_data_asset(self, name, path, version):
        paths = [
            {
                "file": path,
            }
        ]

        data_as_mltable = mltable.from_delimited_files(paths)
        data_as_mltable.save("./customers_table")

        mltable_data_asset = Data(
            name=name,
            type=AssetTypes.MLTABLE,
            path="./customers_table",
            description="MLTable data asset",
            version=version
        )

        self.mlClient.data.create_or_update(mltable_data_asset)
        print("Data asset created successfully.")