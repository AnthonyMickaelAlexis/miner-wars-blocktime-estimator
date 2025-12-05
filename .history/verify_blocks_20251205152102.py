#!/usr/bin/env python3
"""
Verification script to compare manual analysis with API data
"""

from src.data_fetcher import BlockchainDataFetcher
from src.calculator import BlocktimeCalculator
from datetime import datetime

def main():
    print("=" * 60)
    print("Bitcoin Block Time Verification")
    print("=" * 60)
    
    fetcher = BlockchainDataFetcher()
    calculator = BlocktimeCalculator()
    
    # Get the last 20 blocks
    blocks = fetcher.get_last_n_blocks(20)
    block_times = fetcher.get_block_times(blocks)
    
    print(f"\nCurrent time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Analyzing last {len(blocks)} blocks...")
    
    print("\nBlock Details (oldest to newest):")
    for i, block in enumerate(reversed(blocks)):
        height = block.get('height')
        timestamp = block.get('timestamp')
        if timestamp:
            dt = datetime.fromtimestamp(timestamp)
            print(f"  {i+1:2d}. Height {height}: {dt.strftime('%H:%M:%S')}")
    
    print("\nCalculated Intervals:")
    intervals = calculator.calculate_block_intervals(block_times)
    for i, interval in enumerate(intervals):
        minutes = int(interval.total_seconds() // 60)
        seconds = int(interval.total_seconds() % 60)
        print(f"  {i+1:2d}. {minutes:2d}:{seconds:02d}")
    
    print(f"\nStatistics:")
    avg_blocktime = calculator.calculate_average_blocktime(block_times)
    if avg_blocktime:
        print(f"  Average: {calculator.format_timedelta(avg_blocktime)}")
        print(f"  Range: {min(interval.total_seconds() for interval in intervals)/60:.1f} - {max(interval.total_seconds() for interval in intervals)/60:.1f} minutes")
    
    print("\nYour manual intervals for comparison:")
    manual_intervals = ['9:18', '5:19', '6:17', '2:08', '14:00', '16:26', '7:10', '14:00', '9:28']
    for i, interval in enumerate(manual_intervals):
        print(f"  {i+1:2d}. {interval}")
    
    print("\n💡 Note: Block times are constantly changing as new blocks are mined.")
    print("   Run this script again in a few minutes to see updated data.")

if __name__ == "__main__":
    main()
