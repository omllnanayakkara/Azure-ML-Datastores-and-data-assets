from workspace import Workspace

test = Workspace()
test.connect()
# test.create_blob_datastore(
#     name="my_blob_datastore",
#     account_name="lahirustorageaccount",
#     container_name="mycontainer"
# )

# test.create_uri_file_data_asset(
#     name="diabetes-data-asset",
#     path="azureml://subscriptions/c94d6fba-0d29-48cd-9cbb-1f115e688235/resourcegroups/AI-300/workspaces/MyWorkspace/datastores/my_blob_datastore/paths/Dataset/diabetes.csv",
#     version="1"
# )

# test.create_uri_folder_data_asset(
#     name="my-folder-asset",
#     path="azureml://subscriptions/c94d6fba-0d29-48cd-9cbb-1f115e688235/resourcegroups/AI-300/workspaces/MyWorkspace/datastores/my_blob_datastore/paths/Dataset",
#     version="1"
# )

test.create_mltable_data_asset(
    name="customers-mltable-asset",
    path="./customers.csv",
    version="1"
)