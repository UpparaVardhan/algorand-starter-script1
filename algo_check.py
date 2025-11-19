from algosdk import account, mnemonic
from algosdk.v2client import algod

# 1. Setup: Connect to the Algorand Testnet (using free AlgoNode API)
algod_address = "https://testnet-api.algonode.cloud"
algod_token = ""  # No token needed for AlgoNode
algod_client = algod.AlgodClient(algod_token, algod_address)

def create_and_check_account():
    print("--- Algorand Account Manager ---")
    
    # 2. Generate a new account
    private_key, address = account.generate_account()
    print(f"Created new address: {address}")
    
    # 3. Check connection status
    try:
        status = algod_client.status()
        print("Connected to Algorand Testnet successfully.")
        print(f"Last Round: {status['last-round']}")
    except Exception as e:
        print(f"Failed to connect to node: {e}")
        return

    # 4. Check Balance (Should be 0 for a new account)
    try:
        account_info = algod_client.account_info(address)
        print(f"Account Balance: {account_info.get('amount')} microAlgos")
    except Exception as e:
        # New accounts often throw an error until they receive funds, handling that gracefully
        print("Account is fresh and has 0 balance (or is not yet known to the ledger).")

    print("--------------------------------")

if __name__ == "__main__":
    create_and_check_account()