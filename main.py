import time
from tqdm import tqdm

def progress_bar():
    for i in tqdm(range(100), desc="Progress bar"):
        time.sleep(0.01)

progress_bar()
