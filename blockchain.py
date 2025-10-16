import hashlib
import time

class Block:
    def __init__(self, index, some_data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.some_data = some_data
        self.previous_hash = previous_hash
        self.hash = self.calculate_my_hash()

    def calculate_my_hash(self):
        hash_string = str(self.index) + str(self.timestamp) + \
                      str(self.some_data) + str(self.previous_hash)
        return hashlib.sha256(hash_string.encode()).hexdigest()

class TheLedger:
    def __init__(self):
        self.chain = []
        self.create_first_block()

    def create_first_block(self):
        # A simple block to start the chain.
        first_block = Block(0, "first Block", "0")
        self.chain.append(first_block)

    def get_the_last_block(self):
        return self.chain[-1]

    def add_a_block(self, new_data):
        last_block = self.get_the_last_block()
        new_block = Block(
            index=last_block.index + 1,
            some_data=new_data,
            previous_hash=last_block.hash
        )
        self.chain.append(new_block)

    def is_this_chain_legit(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            # Check 1: Has the data in the block been messed with?
            if current_block.hash != current_block.calculate_my_hash():
                print(f"INVALID CHAIN: Data in Block #{current_block.index} looks shady.")
                return False
            
            # Check 2: Is the link between blocks broken?
            if current_block.previous_hash != previous_block.hash:
                print(f"INVALID CHAIN: The link is broken at Block #{current_block.index}.")
                return False
        
        return True

def main():
    my_crypto_ledger = TheLedger()
    my_crypto_ledger.add_a_block(["Riya sends 10 coins to Sameer"])
    my_crypto_ledger.add_a_block(["Sameer sends 3 coins to Aisha"])
    print("--- Initial Blockchain ---")
    for block in my_crypto_ledger.chain:
        print(f"Index: {block.index}, Data: {block.some_data}, Hash: {block.hash}")
    print("\nIs the initial chain legit? -->", my_crypto_ledger.is_this_chain_legit())
    print("-" * 20)
    # --- TAMPERING EXPERIMENT ---
    print("\n!!! A HACKER IS ATTEMPTING TO CHANGE DATA !!!")
    # We're manually editing the data in the second block (index 1).
    my_crypto_ledger.chain[1].some_data = ["Riya sends 1000 coins to Sameer (HACKED)"]
    print("Hacker changed data in Block #1.")
    print("\nIs the chain still legit after tampering? -->", my_crypto_ledger.is_this_chain_legit())

main()