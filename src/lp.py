from random import random
import asyncio

# coroutine to generate work


async def producer(queue):
    print('Producer: Running')
    # generate work
    addresses = {}
    while True:
        # generate a value
        f = open("adr.txt", "r")
        for value in f.readlines():
            # print(value := f.readline())
            # block to simulate work
            # add to the queue, may block
            if value not in addresses:
                await queue.put(value)
                addresses[value] = True
        await asyncio.sleep(0.1)


# coroutine to consume work


async def consumer(queue):
    print('Consumer: Running')
    # consume work
    while True:
        # get a unit of work
        item = await queue.get()
        # report
        print(f'>got {item}')
        # block while processing
        if item:

            await asyncio.sleep(1)
        # mark as completed
        queue.task_done()
    # all done
    print('Consumer: Done')

# entry point coroutine


async def main():
    # create the shared queue
    queue = asyncio.Queue(10)
    # start the consumer
    _ = asyncio.create_task(consumer(queue))
    # create many producers
    producers = [producer(queue) for _ in range(1)]
    # run and wait for the producers to finish
    await asyncio.gather(*producers)
    # wait for the consumer to process all items
    await queue.join()

# start the asyncio program
asyncio.run(main())
