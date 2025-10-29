from sdk.taskbridge_client import TaskBridgeClient

client = TaskBridgeClient(base_url="http://127.0.0.1:5000")


client.login("hari", "password123")
print(client.create_task("Setup API", "Build the TaskBridge backend"))
print(client.get_tasks())