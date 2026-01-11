import asyncio

# A Coroutine means that it's an task with pause possibility.
async def coroutine():
    print('Starting...')
    await asyncio.sleep(2)
    print("Coroutine's end.")

#asyncio.run(coroutine())

async def new_coroutine(task_number):
    print(f'Starting task {task_number}')
    await asyncio.sleep(2)
    print(f'End of task {task_number}')

async def main():
    first_task  = asyncio.create_task(new_coroutine(1))
    second_task = asyncio.create_task(new_coroutine(2))

    await first_task
    await second_task

asyncio.run(main())