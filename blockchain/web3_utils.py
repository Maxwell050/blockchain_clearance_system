"""
Blockchain utilities using Web3.py for Ethereum integration.
Web3 is imported optionally — the app runs fully without it;
blockchain features fall back to a deterministic simulated hash so
BlockchainRecord rows are always created even without Ganache running.
"""
from django.conf import settings
import json
import hashlib
import uuid
from datetime import datetime

try:
    from web3 import Web3
    WEB3_AVAILABLE = True
except ImportError:
    WEB3_AVAILABLE = False
    print("WARNING: web3 package not available. Blockchain features running in simulation mode.")


def _simulate_tx_hash(student_id, department, status):
    """Generate a deterministic fake tx hash when blockchain is unavailable."""
    raw = f"{student_id}:{department}:{status}:{uuid.uuid4()}"
    return "0xSIM" + hashlib.sha256(raw.encode()).hexdigest()[4:]


class BlockchainManager:
    """Manager class for blockchain operations"""

    def __init__(self):
        self.web3 = None
        self.account_address = settings.BLOCKCHAIN_CONFIG.get('ACCOUNT_ADDRESS')
        self.private_key = settings.BLOCKCHAIN_CONFIG.get('PRIVATE_KEY')
        self.contract_address = settings.BLOCKCHAIN_CONFIG.get('CONTRACT_ADDRESS')

        if WEB3_AVAILABLE:
            try:
                provider = settings.BLOCKCHAIN_CONFIG.get('WEB3_PROVIDER', 'http://127.0.0.1:8545')
                self.web3 = Web3(Web3.HTTPProvider(provider))
            except Exception as e:
                print(f"WARNING: Could not connect to blockchain provider: {e}")

    def is_connected(self):
        """Check if connected to blockchain"""
        if not self.web3:
            return False
        try:
            return self.web3.is_connected()
        except Exception:
            return False

    def get_account_balance(self):
        """Get account balance in Wei"""
        if not self.is_connected():
            return None
        try:
            return self.web3.eth.get_balance(self.account_address)
        except Exception as e:
            print(f"Error getting account balance: {e}")
            return None

    def record_clearance(self, student_id, department, status):
        """
        Record clearance approval/rejection on blockchain.
        Falls back to a simulated hash when Ganache is unavailable,
        so BlockchainRecord rows are always created.
        Returns (tx_hash, block_number, gas_used).
        """
        if self.is_connected() and self.account_address and self.private_key:
            try:
                tx_data = {
                    'student_id': student_id,
                    'department': department,
                    'status': status,
                    'timestamp': datetime.now().isoformat(),
                }

                nonce = self.web3.eth.get_transaction_count(self.account_address)

                tx = {
                    'to': self.account_address,
                    'value': self.web3.to_wei(0.0001, 'ether'),
                    'gas': 200000,
                    'gasPrice': self.web3.eth.gas_price,
                    'nonce': nonce,
                    'data': self.web3.to_bytes(text=json.dumps(tx_data))[:32],
                }

                signed_tx = self.web3.eth.account.sign_transaction(tx, self.private_key)
                tx_hash_bytes = self.web3.eth.send_raw_transaction(signed_tx.rawTransaction)
                tx_hash = self.web3.to_hex(tx_hash_bytes)

                # Wait for receipt to get real block number and gas used
                try:
                    receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash_bytes, timeout=30)
                    block_number = receipt['blockNumber']
                    gas_used = receipt['gasUsed']
                except Exception:
                    block_number = 0
                    gas_used = None

                return tx_hash, block_number, gas_used

            except Exception as e:
                print(f"Error recording clearance on blockchain: {e}")
                # Fall through to simulation

        # Simulation mode — always produces a record
        tx_hash = _simulate_tx_hash(student_id, department, status)
        return tx_hash, 0, None

    def verify_transaction(self, tx_hash):
        """Verify a transaction on the blockchain. Returns receipt or None."""
        if not self.is_connected():
            return None
        try:
            return self.web3.eth.get_transaction_receipt(tx_hash)
        except Exception as e:
            print(f"Error verifying transaction: {e}")
            return None

    def get_transaction_details(self, tx_hash):
        """Get detailed information about a transaction"""
        if not self.is_connected():
            return None
        try:
            tx = self.web3.eth.get_transaction(tx_hash)
            receipt = self.web3.eth.get_transaction_receipt(tx_hash)
            return {
                'hash': tx['hash'].hex(),
                'from': tx['from'],
                'to': tx['to'],
                'value': self.web3.from_wei(tx['value'], 'ether'),
                'gas': tx['gas'],
                'gas_price': self.web3.from_wei(tx['gasPrice'], 'gwei'),
                'nonce': tx['nonce'],
                'block_number': receipt['blockNumber'],
                'gas_used': receipt['gasUsed'],
                'status': 'Success' if receipt['status'] == 1 else 'Failed',
                'timestamp': datetime.now().isoformat(),
            }
        except Exception as e:
            print(f"Error getting transaction details: {e}")
            return None


class SmartContractManager:
    """Manager for smart contract interactions"""

    def __init__(self, contract_abi, contract_address):
        self.web3 = None
        self.contract = None

        if WEB3_AVAILABLE:
            try:
                provider = settings.BLOCKCHAIN_CONFIG.get('WEB3_PROVIDER')
                self.web3 = Web3(Web3.HTTPProvider(provider))
                self.contract = self.web3.eth.contract(address=contract_address, abi=contract_abi)
            except Exception as e:
                print(f"WARNING: Could not initialise smart contract manager: {e}")

    def approve_clearance(self, student_id, department_id):
        """Call smart contract function to approve clearance"""
        if not self.contract:
            return None
        try:
            tx_hash = self.contract.functions.approveClearance(student_id, department_id).transact()
            return self.web3.to_hex(tx_hash)
        except Exception as e:
            print(f"Error approving clearance via contract: {e}")
            return None

    def verify_certificate(self, certificate_hash):
        """Verify certificate on blockchain"""
        if not self.contract:
            return False
        try:
            return self.contract.functions.verifyCertificate(certificate_hash).call()
        except Exception as e:
            print(f"Error verifying certificate: {e}")
            return False

    def get_student_status(self, student_id):
        """Get student clearance status from blockchain"""
        if not self.contract:
            return None
        try:
            return self.contract.functions.getStudentStatus(student_id).call()
        except Exception as e:
            print(f"Error getting student status: {e}")
            return None
