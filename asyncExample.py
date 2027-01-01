import asyncio
async def task1():
    print("Task 1 Started!")
    await asyncio.sleep(5)
    print("Task 1 Finished!")

async def task2():
    print("Task 2 Started!")
    await asyncio.sleep(5)
    print("Task 2 Finished!")

async def main():
    await asyncio.gather(task1(),task2()) -# Runs both tasks

asyncio.run(main())