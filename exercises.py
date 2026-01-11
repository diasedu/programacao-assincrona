import asyncio

async def coroutine():
    print('Iniciando temporizados...')
    await asyncio.sleep(3)
    print('Tempo finalizado após 3 segundos')


asyncio.run(coroutine())

async def download(future: asyncio.Future):
    print('Iniciando download...')
    await asyncio.sleep(2)
    future.set_result('Download concluído!')

async def data_analyse(future: asyncio.Future):
    print('Iniciando análise de dados...')
    result = await future
    print(f'Análise de dados concluída com o resultado: {result}!')

async def main():
    future = asyncio.Future()
    first_task  = asyncio.create_task(download(future))
    second_task = asyncio.create_task(data_analyse(future))

    await first_task
    await second_task

asyncio.run(main())

