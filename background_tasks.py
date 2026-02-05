from fastapi import APIRouter, BackgroundTasks
import time

router = APIRouter()

def write_log(message: str):
    time.sleep(5)  # pretend this takes time
    with open("log.txt", "a") as f:
        f.write(message + "\n")

@router.post("/notify")
def notify(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(
        write_log,
        f"Email sent to {email}"
    )
    return {"message": "Request received"}
