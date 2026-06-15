
from huggingface_hub import HfApi

api = HfApi()

api.upload_file(
    path_or_fileobj="train.csv",
    path_in_repo="train.csv",
    repo_id="YOUR_USERNAME/tourism-dataset",
    repo_type="dataset"
)
