"""
Calculator Module

This module handles calculations related to Bitcoin block times and estimations.
"""

import statistics
from datetime import datetime, timedelta
from typing import List, Tuple, Optional


class BlocktimeCalculator:
    """
    Calculates Bitcoin block time statistics and estimations.
    """
    
    def __init__(self):
        self.target_blocktime = timedelta(minutes=10)  # Bitcoin's target block time
    
    def calculate_block_intervals(self, block_times: List[datetime]) -> List[timedelta]:
        """
        Calculate the time intervals between consecutive blocks.
        
        Args:
            block_times: List of block timestamps in chronological order
            
        Returns:
            List of timedelta objects representing intervals between blocks
        """
        if len(block_times) < 2:
            return []
        
        intervals = []
        for i in range(1, len(block_times)):
            interval = block_times[i] - block_times[i-1]
            intervals.append(interval)
        
        return intervals
    
    def calculate_average_blocktime(self, block_times: List[datetime]) -> Optional[timedelta]:
        """
        Calculate the average time between blocks.
        
        Args:
            block_times: List of block timestamps in chronological order
            
        Returns:
            Average blocktime as timedelta, or None if insufficient data
        """
        intervals = self.calculate_block_intervals(block_times)
        
        if not intervals:
            return None
        
        # Calculate average in seconds for precision
        total_seconds = sum(interval.total_seconds() for interval in intervals)
        avg_seconds = total_seconds / len(intervals)
        
        return timedelta(seconds=avg_seconds)
    
    def estimate_next_block_time(self, block_times: List[datetime]) -> Optional[Tuple[timedelta, datetime]]:
        """
        Estimate when the next block will arrive.
        
        Args:
            block_times: List of block timestamps in chronological order
            
        Returns:
            Tuple of (estimated_interval, estimated_arrival_time) or None if insufficient data
        """
        if not block_times:
            return None, None
        
        last_block_time = block_times[-1]
        avg_blocktime = self.calculate_average_blocktime(block_times)
        
        if not avg_blocktime:
            return None, None
        
        # Estimate next block arrival time
        estimated_arrival = last_block_time + avg_blocktime
        
        return avg_blocktime, estimated_arrival
    
    def get_statistics(self, block_times: List[datetime]) -> dict:
        """
        Get comprehensive statistics about block times.
        
        Args:
            block_times: List of block timestamps in chronological order
            
        Returns:
            Dictionary containing various statistics
        """
        if len(block_times) < 2:
            return {
                'error': 'Insufficient data for statistics',
                'blocks_analyzed': len(block_times)
            }
        
        intervals = self.calculate_block_intervals(block_times)
        interval_seconds = [interval.total_seconds() for interval in intervals]
        
        avg_blocktime = self.calculate_average_blocktime(block_times)
        avg_interval = statistics.mean(interval_seconds)
        min_interval = min(interval_seconds)
        max_interval = max(interval_seconds)
        median_interval = statistics.median(interval_seconds)
        
        # Calculate standard deviation
        if len(interval_seconds) > 1:
            std_dev = statistics.stdev(interval_seconds)
        else:
            std_dev = 0
        
        # Convert to minutes for readability
        def seconds_to_minutes(seconds):
            return seconds / 60
        
        return {
            'blocks_analyzed': len(block_times),
            'intervals_analyzed': len(intervals),
            'average_blocktime_minutes': seconds_to_minutes(avg_interval),
            'minimum_interval_minutes': seconds_to_minutes(min_interval),
            'maximum_interval_minutes': seconds_to_minutes(max_interval),
            'median_interval_minutes': seconds_to_minutes(median_interval),
            'standard_deviation_minutes': seconds_to_minutes(std_dev),
            'target_blocktime_minutes': 10.0,  # Bitcoin's target
            'deviation_from_target_minutes': seconds_to_minutes(avg_interval - 600),  # 600 seconds = 10 minutes
            'last_block_time': block_times[-1],
            'time_since_last_block': datetime.now() - block_times[-1] if block_times else None
        }
    
    def format_timedelta(self, td: timedelta) -> str:
        """
        Format a timedelta object into a human-readable string.
        
        Args:
            td: timedelta object to format
            
        Returns:
            Human-readable string representation
        """
        total_seconds = int(td.total_seconds())
        
        if total_seconds < 60:
            return f"{total_seconds} seconds"
        elif total_seconds < 3600:
            minutes = total_seconds // 60
            seconds = total_seconds % 60
            if seconds == 0:
                return f"{minutes} minute{'s' if minutes != 1 else ''}"
            else:
                return f"{minutes} minute{'s' if minutes != 1 else ''} and {seconds} second{'s' if seconds != 1 else ''}"
        else:
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            return f"{hours} hour{'s' if hours != 1 else ''} and {minutes} minute{'s' if minutes != 1 else ''}"


def main():
    """
    Test function for the calculator.
    """
    calculator = BlocktimeCalculator()
    
    # Create test data - simulate 20 blocks with various intervals
    base_time = datetime.now() - timedelta(minutes=200)  # Start 200 minutes ago
    test_block_times = []
    
    for i in range(20):
        # Simulate variable block times (mostly around 10 minutes)
        import random
        interval_minutes = 10 + random.uniform(-3, 5)  # Between 7-15 minutes
        if i == 0:
            test_block_times.append(base_time)
        else:
            test_block_times.append(test_block_times[-1] + timedelta(minutes=interval_minutes))
    
    print("Testing calculator with simulated data...")
    
    stats = calculator.get_statistics(test_block_times)
    avg_blocktime, next_block_time = calculator.estimate_next_block_time(test_block_times)
    
    print(f"\nStatistics:")
    for key, value in stats.items():
        if isinstance(value, timedelta):
            print(f"  {key}: {calculator.format_timedelta(value)}")
        elif isinstance(value, datetime):
            print(f"  {key}: {value.strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print(f"  {key}: {value}")
    
    if avg_blocktime and next_block_time:
        print(f"\nEstimated next block:")
        print(f"  Expected interval: {calculator.format_timedelta(avg_blocktime)}")
        print(f"  Expected arrival: {next_block_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        time_until_next = next_block_time - datetime.now()
        if time_until_next.total_seconds() > 0:
            print(f"  Time until then: {calculator.format_timedelta(time_until_next)}")
        else:
            print(f"  Next block was expected {calculator.format_timedelta(-time_until_next)} ago")


if __name__ == "__main__":
    main()
