from workspace import AzWorkspace
import uuid
from dotenv import load_dotenv
import os

load_dotenv()

workspace_id = "cbbd9"

test = AzWorkspace(f"MyWorkspace-{workspace_id}")

test.create_blob_datastore(
    name="my_blob_datastore",
    account_name="lahirustorageaccount",
    container_name="mycontainer"
)

test.create_uri_file_data_asset(
    name="diabetes-data-asset",
    path=f"azureml://subscriptions/{os.getenv("SUBSCRIPTION_ID")}/resourcegroups/{os.getenv("RESOURCE_GROUP")}/workspaces/MyWorkspace/datastores/my_blob_datastore/paths/Dataset/diabetes.csv",
    version="1"
)

test.create_uri_folder_data_asset(
    name="my-folder-asset",
    path=f"azureml://subscriptions/{os.getenv("SUBSCRIPTION_ID")}/resourcegroups/{os.getenv("RESOURCE_GROUP")}/workspaces/MyWorkspace/datastores/my_blob_datastore/paths/Dataset",
    version="1"
)

test.create_mltable_data_asset(
    name="customers-mltable-asset",
    path="./customers.csv",
    version="1"
)

test.create_compute_instance(
    name=f"ci-{workspace_id}"
)

test.create_compute_cluster(
    name=f"Amlcompute-{workspace_id}",
    max_instances=3
)

test.create_custom_environment_using_docker("my-custom-env", "pytorch/pytorch:2.11.0-cuda12.8-cudnn9-devel")

test.create_custom_environment_using_docker_with_conda(name="my-custom-env-with-conda", conda_file_path="./conda_env.yml")