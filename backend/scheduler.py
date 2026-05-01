from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()

def start():
    from main import collect_all
    scheduler.add_job(collect_all, "interval", minutes=30, id="collect_hot")
    scheduler.start()

def stop():
    scheduler.shutdown()
