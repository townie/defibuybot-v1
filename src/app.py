import asyncio
from flask import Flask
import json
from web3 import Web3, HTTPProvider

from .v2_pair import UNISWAP_V2_PAIR_ABI


async def abar(a):
    print(a)

loop = asyncio.get_event_loop()
app = Flask(__name__)

ABI = json.loads(UNISWAP_V2_PAIR_ABI)  # replace with the correct ABI

# instantiate Web3 instance
w3 = Web3(HTTPProvider(
    "https://mainnet.infura.io/v3/f090df99098748f9b153c56703dc2416"))


def handle_event(event):
    print(event)
    # and whatever


async def log_loop(event_filter, poll_interval):
    while True:
        for event in event_filter.get_new_entries():
            handle_event(event)
        await asyncio.sleep(poll_interval)


async def add_listener(address):
    # address = '0x831F9D133f25EdB0aa72956232EcbC3B95988377'  # Uniswap Router
    ABI = json.loads(UNISWAP_V2_PAIR_ABI)  # replace with the correct ABI

    # Setup contract
    pair_contract = w3.eth.contract(address=address, abi=ABI)
    event_filter = pair_contract.events.Swap.create_filter(
        fromBlock="latest", toBlock="latest")

    loop.run_until_complete(asyncio.gather(log_loop(event_filter, 2)))


@app.route("/<address>")
def address(address):

    # Setup contract
    # pair_contract = w3.eth.contract(address=address, abi=ABI)
    # event_filter = pair_contract.events.Swap.create_filter(
    #     fromBlock="latest", toBlock="latest")

    # loop.run_until_complete(log_loop(event_filter, 2))
    loop.call_soon(add_listener(address))
    return "OK"


@app.route("/")
def notify():
    loop.run_until_complete(abar("abar"))
    return "OK"


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
