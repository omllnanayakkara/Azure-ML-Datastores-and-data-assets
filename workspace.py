from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential
from azure.ai.ml.entities import AzureBlobDatastore, Data, ComputeInstance, AmlCompute, Workspace, Environment
from azure.ai.ml.constants import AssetTypes
import mltable
from dotenv import load_dotenv
import os

load_dotenv()

class AzWorkspace:
    def __init__(self, name):
        workspaces = MLClient(subscription_id=os.getenv("SUBSCRIPTION_ID"),resource_group_name=os.getenv("RESOURCE_GROUP"), credential=DefaultAzureCredential()).workspaces.list()
        result = next((wp for wp in workspaces if wp.name == name), None)
        if result != None:
            self.mlClient = MLClient(subscription_id=os.getenv("SUBSCRIPTION_ID"),resource_group_name=os.getenv("RESOURCE_GROUP"), workspace_name=result.name, credential=DefaultAzureCredential())
        else:
            new_wp = Workspace(
                name=name,
            )
            MLClient(subscription_id=os.getenv("SUBSCRIPTION_ID"),resource_group_name=os.getenv("RESOURCE_GROUP"), credential=DefaultAzureCredential()).workspaces.begin_create(new_wp).result()
            self.mlClient = MLClient(subscription_id=os.getenv("SUBSCRIPTION_ID"),resource_group_name=os.getenv("RESOURCE_GROUP"), workspace_name=name, credential=DefaultAzureCredential())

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

    def create_compute_instance(self, name, size="Standard_DS11_v2"):
        instance = ComputeInstance(
            name=name,
            size=size
        )
        self.mlClient.begin_create_or_update(instance).result()
        print(f"Compute instance with name {name} created successfully.")

    def create_compute_cluster(self, name, size="Standard_DS11_v2", min_instances=0, max_instances=2):
        instance = AmlCompute(
            name=name,
            size=size,
            min_instances=min_instances,
            max_instances=max_instances
        )
        self.mlClient.begin_create_or_update(instance).result()
        print(f"Compute cluster with name {name} created successfully.")

    def create_custom_environment_using_docker(self, name, image="mcr.microsoft.com/azureml/openmpi3.1.2-ubuntu18.04"):
        env = Environment(
            name=name,
            image=image,
            description="Custom environment using a docker image"
        )
        self.mlClient.environments.create_or_update(env)
        print(f"Custom environment with name {name} created successfully.")

    def create_custom_environment_using_docker_with_conda(self, name, image="mcr.microsoft.com/azureml/openmpi3.1.2-ubuntu18.04", conda_file_path="./conda_env.yml"):
        env = Environment(
            name=name,
            image=image,
            description="Custom environment using a docker image",
            conda_file=conda_file_path
        )
        self.mlClient.environments.create_or_update(env)
        print(f"Custom environment using Conda specs with name {name} created successfully.")