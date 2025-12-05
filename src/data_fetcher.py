"""
Data Fetcher Module

This module handles fetching blockchain data from public Bitcoin APIs.
"""

import requests
import time
from typing import List, Dict, Optional
from datetime import datetime


class BlockchainDataFetcher:
    """
    Fetches Bitcoin blockchain data from public APIs.
    """
    
    def __init__(self):
        self.mempool_api_url = "https://mempool.space/api/v"
        self.blockstream_api_url = "https://blockstream.info/api"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Miner-Wars-Blocktime-Estimator/1.0.0'
        })
    
    def get_latest_block_hash(self) -> Optional[str]:
        """
        Get hash of the latest block.
        
        Returns:
            The latest block hash or None if request fails
        """
        try:
            response = self.session.get(f"{self.blockstream_api_url}/blocks/tip/hash")
            response.raise_for_status()
            return response.text.strip()
        except requests.RequestException as e:
            print(f"Error fetching latest block hash: {e}")
            return None
    
    def get_block_info(self, block_hash: str) -> Optional[Dict]:
        """
        Get detailed information about a specific block.
        
        Args:
            block_hash: The hash of the block to fetch
            
        Returns:
            Dictionary containing block information or None if request fails
        """
        try:
            response = self.session.get(f"{self.blockstream_api_url}/block/{block_hash}")
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching block info for {block_hash}: {e}")
            return None
    
    def get_last_n_blocks(self, n: int = 20) -> List[Dict]:
        """
        Get information about last n blocks.
        
        Args:
            n: Number of recent blocks to fetch (default: 20)
            
        Returns:
            List of dictionaries containing block information
        """
        # For small numbers (≤10), use mempool.space API (faster)
        if n <= 10:
            try:
                response = self.session.get("https://mempool.space/api/blocks")
                response.raise_for_status()
                blocks_data = response.json()
                
                print(f"Analyzing the last {n} blocks...")
                
                # Return first n blocks (already in newest to oldest order)
                return blocks_data[:n]
                
            except requests.RequestException as e:
                print(f"Error fetching blocks from mempool.space: {e}")
                print("Falling back to blockstream.info...")
        
        # For larger numbers (>10) or fallback, use blockstream.info
        print(f"Analyzing the last {n} blocks...")
        
        blocks = []
        current_hash = self.get_latest_block_hash()
        
        if not current_hash:
            print("Failed to get latest block hash")
            return blocks
        
        for i in range(n):
            if not current_hash:
                break
                
            block_info = self.get_block_info(current_hash)
            if not block_info:
                break
            
            blocks.append(block_info)
            current_hash = block_info.get('previousblockhash')
            
            # Small delay to avoid rate limiting
            time.sleep(0.1)
        
        return blocks
    
    def get_block_times(self, blocks: List[Dict]) -> List[datetime]:
        """
        Extract block timestamps from block information.
        
        Args:
            blocks: List of block information dictionaries
            
        Returns:
            List of datetime objects (sorted from oldest to newest)
        """
        block_times = []
        
        for block in reversed(blocks):  # Reverse to get chronological order
            timestamp = block.get('timestamp')
            if timestamp:
                block_times.append(datetime.fromtimestamp(timestamp))
        
        return block_times


def main():
    """
    Test function for the data fetcher.
    """
    fetcher = BlockchainDataFetcher()
    blocks = fetcher.get_last_n_blocks(5)
    
    if blocks:
        print(f"Successfully fetched {len(blocks)} blocks")
        for i, block in enumerate(blocks):
            height = block.get('height', 'Unknown')
            timestamp = block.get('timestamp', 'Unknown')
            hash_short = block.get('id', 'Unknown')[:8]
            print(f"Block {i+1}: {hash_short}... (Height: {height}, Time: {timestamp})")
    else:
        print("Failed to fetch blocks")


if __name__ == "__main__":
    main()
