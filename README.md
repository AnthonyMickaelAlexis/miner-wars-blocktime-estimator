# Miner Wars Blocktime Estimator

[![Miner Wars Blocktime Estimator](https://img.shields.io/badge/Miner%20Wars-Blocktime%20Estimator-blue.svg)](https://github.com/AnthonyMickaelAlexis/miner-wars-blocktime-estimator)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple and effective tool that analyzes public Bitcoin blockchain data to calculate the average time between the last 20 blocks. The objective is to provide a reliable estimate of the next block's arrival time to help **GoMining Miner Wars** players optimize their gameplay strategy.

---

## 🎯 Objective

In Miner Wars, timing is crucial. This project aims to give our clan a strategic advantage by enabling us to:
- Synchronize the activation of boosts and expensive spells
- Maximize scores in the final seconds of a round
- Make informed decisions based on real data

---

## ✨ Features

- 📊 **Automatic retrieval** of data from the last 20 blocks on the Bitcoin blockchain
- ⏱️ **Real-time calculation** of the average time between blocks
- 📈 **Estimation** of the probable arrival time of the next block
- 🖥️ **Simple and clear** command-line interface
- 📊 **Detailed statistics** including volatility analysis
- 💡 **Strategy recommendations** for optimal gameplay timing
- (Future) 🚨 **Configurable alert system** (e.g., "Next block expected in 30 seconds!")

---

## 🚨 Important Disclaimer

This software is a **public data analysis tool**. It does not interact with GoMining servers in any way, does not modify the game, and does not automate any account actions. Its use complies with GoMining's rules as it is based on transparent and accessible information to everyone. It was developed with a spirit of strategy, not cheating.

---

## 🛠️ Installation and Prerequisites

This project is developed in Python. Make sure you have Python 3.8 or higher installed.

1. **Clone this repository:**
    ```bash
    git clone https://github.com/AnthonyMickaelAlexis/miner-wars-blocktime-estimator.git
    cd miner-wars-blocktime-estimator
    ```

2. **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 💻 Usage

Run the script from your terminal to get an instant estimate.

### Basic Usage
```bash
python main.py
```

### 🎯 **Interesting Command Examples**

#### **Different Block Analysis Sizes**
```bash
# Quick analysis (5 blocks) - Fast but less accurate
python main.py --blocks 5

# Standard analysis (10 blocks) - Good balance
python main.py --blocks 10

# Detailed analysis (20 blocks) - Most accurate (default)
python main.py --blocks 20

# Extended analysis (30 blocks) - For historical patterns
python main.py --blocks 30

# Custom analysis (15 blocks) - Your preferred number
python main.py --blocks 15
```

#### **Output Format Options**
```bash
# Full detailed analysis with strategy tips
python main.py --blocks 10

# Statistics only - Clean output for data analysis
python main.py --blocks 10 --stats-only

# Minimal output - Perfect for scripting and automation
python main.py --blocks 10 --quiet

# Ultra-minimal - Just the numbers (for integrations)
python main.py --blocks 5 --quiet
```

#### **Real-world Scenarios**
```bash
# Before a Miner Wars round starts - check current timing
python main.py --blocks 20

# During intense gameplay - quick updates
python main.py --blocks 5 --stats-only

# For strategy planning - detailed historical view
python main.py --blocks 30

# For automated monitoring - script-friendly output
python main.py --blocks 10 --quiet

# For clan coordination - send to Discord/team
python main.py --blocks 15 --stats-only
```

#### **🕐 Precise Block Time Analysis**
```bash
# Show exact timing resolution of last 10 blocks
python main.py --blocks-time 10

# Quick timing check of last 5 blocks
python main.py --blocks-time 5

# Detailed timing analysis of last 20 blocks
python main.py --blocks-time 20

# Historical timing patterns (last 30 blocks)
python main.py --blocks-time 30

# Custom timing resolution
python main.py --blocks-time [NUMBER]
```

#### **⚡ Intervals-Only Analysis (Clean Output)**
```bash
# Show only intervals between blocks (no timestamps) - Perfect for quick analysis
python main.py --blocks-time-only 10

# Quick intervals check of last 5 blocks
python main.py --blocks-time-only 5

# Detailed intervals analysis of last 20 blocks
python main.py --blocks-time-only 20

# Historical intervals patterns (last 30 blocks)
python main.py --blocks-time-only 30

# Custom intervals resolution
python main.py --blocks-time-only [NUMBER]

# Alternative alias
python main.py --intervals-only 10
```

#### **Power User Combinations**
```bash
# Fast analysis with minimal output (for quick checks)
python main.py --blocks 5 --quiet

# Comprehensive analysis with full details (for planning)
python main.py --blocks 30

# Balanced approach (good for most situations)
python main.py --blocks 10

# Production monitoring (reliable data, clean output)
python main.py --blocks 15 --stats-only

# Precise timing for strategy planning
python main.py --blocks-time 15
```

### Command Reference
```bash
# Get all available options
python main.py --help

# Default behavior (20 blocks, full output)
python main.py

# Specific number of blocks
python main.py --blocks [NUMBER]

# Precise time resolution (NEW!)
python main.py --blocks-time [NUMBER]

# Intervals only - clean output without timestamps (NEWEST!)
python main.py --blocks-time-only [NUMBER]

# Output options
python main.py --stats-only    # Statistics only, no tips
python main.py --quiet         # Minimal output, numbers only
```

### Expected Output Examples

**Full Analysis Output:**
```
============================================================
    Miner Wars Blocktime Estimator
    Bitcoin Block Time Analysis Tool
============================================================

Analyzing the last 20 blocks...
📊 ANALYSIS RESULTS
------------------------------
🔍 Blocks analyzed: 20
⏱️  Average block time: 9 minutes and 45 seconds
🎯 Target block time: 10 minutes 0 seconds
📈 Deviation from target: -0.2 minutes faster
📏 Range: 7.2 - 14.8 minutes
📊 Standard deviation: 1.8 minutes

🚀 NEXT BLOCK ESTIMATION
------------------------------
⏰ Estimated arrival: 15:23:45
⌛ Time until then: 8 minutes and 12 seconds

💡 MINER WARS STRATEGY TIPS
------------------------------
🎯 OPTIMAL WINDOW (3-10 minutes)
   - Good time to use medium-cost abilities
   - Monitor for any sudden changes
```

**Minimal Script Output:**
```bash
python main.py --quiet
# Output: 585 492
# (average_blocktime_seconds time_until_next_seconds)
```

---

## 📊 Understanding the Output

### Statistics Section
- **Blocks analyzed**: Number of recent blocks included in the analysis
- **Average block time**: Calculated average time between consecutive blocks
- **Target block time**: Bitcoin's ideal 10-minute block time
- **Deviation from target**: How much the current average differs from the ideal
- **Range**: Minimum and maximum intervals observed
- **Standard deviation**: Measure of block time volatility

### Strategy Tips
The tool provides contextual recommendations based on:
- **Time until next block**: Immediate timing recommendations
- **Volatility**: Warning if block times are unpredictable
- **Historical patterns**: Based on recent blockchain behavior

---

## 🏗️ Project Structure

```
miner-wars-blocktime-estimator/
├── .gitignore              # Ignore unwanted files (cache, etc.)
├── LICENSE                 # MIT license file
├── README.md               # This file
├── requirements.txt        # Python dependencies
├── main.py                 # Main application entry point
└── src/
    ├── __init__.py         # Package initialization
    ├── data_fetcher.py     # Logic for retrieving blockchain data
    └── calculator.py       # Logic for calculating averages and estimates
```

---

## 🔧 Technical Details

### Data Source
This tool uses the **Blockstream API** to fetch public Bitcoin blockchain data:
- Endpoint: `https://blockstream.info/api`
- Data retrieved: Block timestamps, heights, and hashes
- Rate limiting: Built-in delays to respect API limits

### Calculation Method
1. **Data Collection**: Retrieves last N blocks (default: 20)
2. **Interval Calculation**: Computes time differences between consecutive blocks
3. **Statistical Analysis**: Calculates average, median, standard deviation
4. **Estimation**: Projects next block arrival based on historical average
5. **Strategy Mapping**: Translates timing into actionable gameplay recommendations

### Accuracy Considerations
- **Historical data**: Based on recent blockchain behavior
- **Statistical nature**: Bitcoin block times have natural variance
- **Network conditions**: Mining difficulty, hashrate fluctuations affect timing
- **Recommendation**: Use as timing guidance, not absolute prediction

---

## 🤝 Contributing

This project is open to clan members. If you have ideas to improve it (new features, optimizations, GUI, etc.), feel free to:

1. **Fork this repository**
2. **Create a new branch** for your feature (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -am 'Add an amazing feature'`)
4. **Push the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

### Development Setup
```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/miner-wars-blocktime-estimator.git
cd miner-wars-blocktime-estimator

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/  # (when tests are added)

# Run the application
python main.py
```

---

## 📄 License

This project is licensed under the `MIT License`. This means you are free to use, modify, and distribute it as you see fit. See the [LICENSE](LICENSE) file for more details.

---

## 🙏 Acknowledgments

- To the clan members for their feedback and motivation
- To the **GoMining** team for this exciting game
- To the **Bitcoin** community for maintaining public blockchain data
- To **Blockstream** for providing reliable API access

---

## 📈 Future Roadmap

### Planned Features
- [ ] **Alert System**: Configurable notifications for specific time thresholds
- [ ] **GUI Interface**: User-friendly graphical interface for non-technical users
- [ ] **Historical Analysis**: Long-term trend analysis and pattern detection
- [ ] **Multi-exchange Data**: Additional blockchain data sources for redundancy
- [ ] **Mobile App**: iOS/Android companion app for on-the-go monitoring
- [ ] **Team Coordination**: Shared alerts and timing synchronization for clan members

### Potential Enhancements
- [ ] **Machine Learning**: Predictive models using historical patterns
- [ ] **WebSocket Integration**: Real-time block notifications
- [ ] **Statistical Dashboard**: Advanced analytics and visualization
- [ ] **API Service**: Expose functionality as a web service
- [ ] **Integration**: Direct integration with Miner Wars (if API becomes available)

---

## 🐛 Troubleshooting

### Common Issues

**"Failed to fetch blockchain data"**
- Check your internet connection
- Verify the Blockstream API is accessible (https://blockstream.info/api)
- Try again after a few moments (temporary API issues)

**"Insufficient data for analysis"**
- The tool needs at least 2 blocks to calculate intervals
- This error is rare but can occur during network issues

**"Unexpected error occurred"**
- Ensure Python 3.8+ is installed
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check for any firewall/proxy restrictions

### Performance Tips
- Use `--blocks 10` for faster analysis (less accurate)
- Use `--quiet` for minimal processing overhead
- Cache results locally if running frequently

---

## 📞 Support

If you encounter issues or have suggestions:

1. **Check existing issues** on GitHub
2. **Create a new issue** with detailed information:
   - Python version
   - Operating system
   - Error message
   - Steps to reproduce
3. **Join our clan Discord** for real-time support (link available to clan members)

---

**Happy mining, and may your block time estimations be ever in your favor! 🚀⛏️**
