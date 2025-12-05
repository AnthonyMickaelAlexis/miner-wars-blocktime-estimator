#!/usr/bin/env python3
"""
Miner Wars Blocktime Estimator

A tool to estimate the time of the next Bitcoin block and optimize your strategy in GoMining's Miner Wars.
"""

import sys
import argparse
from datetime import datetime
from src.data_fetcher import BlockchainDataFetcher
from src.calculator import BlocktimeCalculator


def print_header():
    """Print the application header."""
    print("=" * 60)
    print("    Miner Wars Blocktime Estimator")
    print("    Bitcoin Block Time Analysis Tool")
    print("=" * 60)
    print()


def print_results(calculator, stats, avg_blocktime, next_block_time):
    """Print the analysis results in a formatted way."""
    print("📊 ANALYSIS RESULTS")
    print("-" * 30)
    
    if 'error' in stats:
        print(f"❌ Error: {stats['error']}")
        return
    
    # Basic statistics
    print(f"🔍 Blocks analyzed: {stats['blocks_analyzed']}")
    print(f"⏱️  Average block time: {calculator.format_timedelta(avg_blocktime)}")
    print(f"🎯 Target block time: 10 minutes 0 seconds")
    
    deviation = stats['deviation_from_target_minutes']
    if abs(deviation) < 0.5:
        deviation_text = "On target"
    elif deviation > 0:
        deviation_text = f"+{deviation:.1f} minutes slower"
    else:
        deviation_text = f"{deviation:.1f} minutes faster"
    
    print(f"📈 Deviation from target: {deviation_text}")
    
    print(f"📏 Range: {stats['minimum_interval_minutes']:.1f} - {stats['maximum_interval_minutes']:.1f} minutes")
    print(f"📊 Standard deviation: {stats['standard_deviation_minutes']:.1f} minutes")
    
    print()
    print("🚀 NEXT BLOCK ESTIMATION")
    print("-" * 30)
    
    if next_block_time:
        time_until_next = next_block_time - datetime.now()
        
        if time_until_next.total_seconds() > 0:
            print(f"⏰ Estimated arrival: {next_block_time.strftime('%H:%M:%S')}")
            print(f"⌛ Time until then: {calculator.format_timedelta(time_until_next)}")
        else:
            overdue = -time_until_next
            print(f"⚠️  Next block was expected {calculator.format_timedelta(overdue)} ago!")
            print("   This suggests a longer than average interval...")
    else:
        print("❌ Unable to estimate next block time")
    
    print()
    print("💡 MINER WARS STRATEGY TIPS")
    print("-" * 30)
    
    if time_until_next.total_seconds() > 0:
        seconds_until = time_until_next.total_seconds()
        
        if seconds_until < 60:
            print("🔥 NEXT BLOCK IMMINENT! (< 1 minute)")
            print("   - Activate expensive boosts NOW!")
            print("   - Prepare for final push")
        elif seconds_until < 180:
            print("⚡ GET READY! (1-3 minutes)")
            print("   - Prepare your spell sequence")
            print("   - Coordinate with team members")
        elif seconds_until < 600:
            print("🎯 OPTIMAL WINDOW (3-10 minutes)")
            print("   - Good time to use medium-cost abilities")
            print("   - Monitor for any sudden changes")
        else:
            print("😴 LONG WAIT AHEAD (> 10 minutes)")
            print("   - Save expensive abilities for later")
            print("   - Focus on resource gathering")
    
    if stats['standard_deviation_minutes'] > 2:
        print("⚠️  HIGH VOLATILITY DETECTED!")
        print("   - Block times are very unpredictable")
        print("   - Consider waiting for more stable periods")
    
    print()


def show_blocks_time(num_blocks, intervals_only=False):
    """Show precise time resolution of the last N blocks."""
    print("=" * 60)
    print("    Miner Wars Blocktime Estimator")
    print("    Precise Block Time Resolution")
    print("=" * 60)
    print()
    
    # Initialize components
    fetcher = BlockchainDataFetcher()
    
    try:
        # Fetch blockchain data
        blocks = fetcher.get_last_n_blocks(num_blocks)
        
        if not blocks:
            print("❌ Failed to fetch blockchain data")
            print("   Please check your internet connection and try again")
            sys.exit(1)
        
        # Extract block timestamps
        block_times = fetcher.get_block_times(blocks)
        
        if len(block_times) < 2:
            print("❌ Insufficient data for analysis")
            print("   Need at least 2 blocks to calculate intervals")
            sys.exit(1)
        
        print(f"📊 Time resolution of last {num_blocks} blocks:")
        print("-" * 40)
        
        # Show each block with precise timing
        for i, (block, block_time) in enumerate(zip(blocks, block_times)):
            height = block.get('height', 'Unknown')
            hash_short = block.get('id', 'Unknown')[:8]
            
            if intervals_only:
                # Only show intervals, no timestamps
                if i > 0:
                    prev_time = block_times[i-1]
                    interval = block_time - prev_time
                    minutes = int(interval.total_seconds() // 60)
                    seconds = int(interval.total_seconds() % 60)
                    print(f"{minutes}m {seconds}s")
            else:
                # Full display with timestamps
                if i == 0:
                    print(f"Block {height} ({hash_short}...) - Oldest block")
                    print(f"  Time: {block_time.strftime('%H:%M:%S')}")
                    print(f"  Timestamp: {block_time.strftime('%Y-%m-%d %H:%M:%S')}")
                elif i == len(blocks) - 1:
                    print(f"Block {height} ({hash_short}...) - Current block")
                    print(f"  Time: {block_time.strftime('%H:%M:%S')}")
                    print(f"  Timestamp: {block_time.strftime('%Y-%m-%d %H:%M:%S')}")
                else:
                    prev_time = block_times[i-1]
                    interval = block_time - prev_time
                    print(f"Block {height} ({hash_short}...) - {block_time.strftime('%H:%M:%S')}")
                    print(f"  Time: {block_time.strftime('%Y-%m-%d %H:%M:%S')}")
                    minutes = int(interval.total_seconds() // 60)
                    seconds = int(interval.total_seconds() % 60)
                    print(f"  Interval from previous: {minutes}m {seconds}s")
        
        print("-" * 40)
        print(f"📈 Total time span: {block_times[-1] - block_times[0]}")
        print(f"📏 Average interval: {(block_times[-1] - block_times[0]) / (len(block_times) - 1)}")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Analysis interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        sys.exit(1)


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(
        description="Estimate Bitcoin block times for GoMining Miner Wars strategy optimization",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Analyze last 20 blocks
  python main.py --blocks 10        # Analyze last 10 blocks
  python main.py --stats-only       # Show only statistics, no strategy tips
        """
    )
    
    parser.add_argument(
        '--blocks', '-b',
        type=int,
        default=20,
        help='Number of recent blocks to analyze (default: 20)'
    )
    
    parser.add_argument(
        '--stats-only', '-s',
        action='store_true',
        help='Show only statistics, no strategy tips'
    )
    
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Minimal output (for scripting)'
    )
    
    parser.add_argument(
        '--blocks-time', '-t',
        type=int,
        help='Show precise time resolution of the last N blocks'
    )
    
    parser.add_argument(
        '--blocks-time-only', '--intervals-only',
        type=int,
        help='Show only intervals between the last N blocks (no timestamps)'
    )
    
    args = parser.parse_args()
    
    # Handle --blocks-time option (mutually exclusive with other options)
    if args.blocks_time:
        show_blocks_time(args.blocks_time, intervals_only=False)
        return
    
    # Handle --blocks-time-only option
    if getattr(args, 'blocks_time_only', None):
        show_blocks_time(args.blocks_time_only, intervals_only=True)
        return
    
    if not args.quiet:
        print_header()
    
    # Initialize components
    fetcher = BlockchainDataFetcher()
    calculator = BlocktimeCalculator()
    
    try:
        # Fetch blockchain data
        blocks = fetcher.get_last_n_blocks(args.blocks)
        
        if not blocks:
            print("❌ Failed to fetch blockchain data")
            print("   Please check your internet connection and try again")
            sys.exit(1)
        
        # Extract block timestamps
        block_times = fetcher.get_block_times(blocks)
        
        if len(block_times) < 2:
            print("❌ Insufficient data for analysis")
            print("   Need at least 2 blocks to calculate intervals")
            sys.exit(1)
        
        # Perform calculations
        stats = calculator.get_statistics(block_times)
        avg_blocktime, next_block_time = calculator.estimate_next_block_time(block_times)
        
        if args.quiet:
            # Minimal output for scripting
            if avg_blocktime and next_block_time:
                time_until = next_block_time - datetime.now()
                print(f"{int(avg_blocktime.total_seconds())} {int(time_until.total_seconds())}")
            else:
                print("ERROR: Unable to calculate")
        elif args.stats_only:
            # Statistics only
            print(f"Blocks analyzed: {stats['blocks_analyzed']}")
            print(f"Average block time: {calculator.format_timedelta(avg_blocktime)}")
            if next_block_time:
                time_until = next_block_time - datetime.now()
                if time_until.total_seconds() > 0:
                    print(f"Time until next block: {calculator.format_timedelta(time_until)}")
                else:
                    print(f"Next block overdue by: {calculator.format_timedelta(-time_until)}")
        else:
            # Full output with strategy tips
            print_results(calculator, stats, avg_blocktime, next_block_time)
    
    except KeyboardInterrupt:
        print("\n\n⏹️  Analysis interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
