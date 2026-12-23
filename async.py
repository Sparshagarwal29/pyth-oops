# Async.io 
# baiscally the main thing is like we got two api calling and some fuction is going to make the sytem wait the async function would skip that wait and the next instruction would be executed and then the async function would be completed and the result would be returned.


import asyncio
import time


await asyncio.sleep(1)  # Simulating an asynchronous operation , non blocking i/o opreation  sleep for 1 second


#  asyncio i sa python libary 
#  understand it with this example like --> subway your order is been prepared first then move to then coustoer 
#  where as in mc donnel you gave the order and then you wait for the order to be prepared and then you get the order. prepartion is done in background 

time.sleep (1)# normal fucntion that is synchronous and blocking i/o operation  sleep for 1 second

await function() # await is used to wait for the result of an asynchronous function. It is used to pause the execution of the current function until the awaited function is completed and returns a result.

#  await and asych goes hand and hand , if we need to use await function then we need to put asych fuction 


#  three main types of awaitable objects in asyncio are:
# Coroutine  -> Object returned by calling an async def function; defines pausable work that runs only when awaited or scheduled.
# Task--> Subclass of Future that wraps a coroutine so the event loop starts running it concurrently in the background.
# Future --> Low-level promise-like object representing an eventual result or exception that hasn't arrived yet.

async def async_function(test):
    print("async parameter")
    await asyncio.sleep(0.1)
    return f"async result {test}"
async def main():
    coroutines_obj = async_function("TEST")  
    print(coroutines_obj)
    