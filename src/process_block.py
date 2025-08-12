import json
from web3 import Web3, HTTPProvider
import asyncio
from v2_pair import UNISWAP_V2_PAIR_ABI
# instantiate Web3 instance
w3 = Web3(HTTPProvider(
    "https://mainnet.infura.io/v3/f090df99098748f9b153c56703dc2416"))


def handle_event(event):
    print(event)
    # and whatever


new_block_filter = w3.eth.filter('latest')
new_block_filter.get_new_entries()


async def log_loop(event_filter, poll_interval):
    while True:
        for event in event_filter.get_new_entries():
            handle_event(event)
        await asyncio.sleep(poll_interval)


def main():
    address = '0x831F9D133f25EdB0aa72956232EcbC3B95988377'  # Uniswap Router
    ABI = json.loads(UNISWAP_V2_PAIR_ABI)  # replace with the correct ABI

    # Setup contract
    pair_contract = w3.eth.contract(address=address, abi=ABI)
    event_filter = pair_contract.events.Swap.create_filter(
        fromBlock="latest", toBlock="latest")

    loop = asyncio.get_event_loop()
    try:
        loop.run_until_complete(asyncio.gather(log_loop(event_filter, 2)))
    finally:
        loop.close()


def main_2():
    new_block_filter = w3.eth.filter('latest')
    ev = new_block_filter.get_all_entries()
    import pdb
    pdb.set_trace()


if __name__ == '__main__':
    main_2()
