# BESS EU/CEE Modeling Toolkit

A comprehensive Python toolkit for techno-economic modeling of utility-scale Battery Energy Storage Systems (BESS) tailored for the European Union (EU) and Central and Eastern Europe (CEE) regulatory environment.

## Overview

This toolkit enables detailed analysis of BESS investments, operational strategies, and revenue optimization across multiple European electricity markets. It provides:

- **Technical Modeling**: Physics-based battery models including efficiency, degradation, and constraints
- **Financial Analysis**: Comprehensive cost-benefit analysis with multiple financing structures
- **Market Integration**: ENTSO-e data integration and EU/CEE market rule compliance
- **Optimization**: Advanced dispatch optimization for multiple revenue streams
- **Risk Analysis**: Scenario analysis and sensitivity testing
- **Interactive Tools**: Jupyter notebooks with tutorials and examples

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/your-org/BESS-EU-CEE-Modeling-Toolkit.git
cd BESS-EU-CEE-Modeling-Toolkit

# Install dependencies
pip install -r requirements.txt

# Install the package in development mode
pip install -e .
```

### Basic Usage

```python
from bess_toolkit import BatterySystem, MarketData, Optimizer

# Configure a battery system
battery = BatterySystem(
    power_capacity=100,  # MW
    energy_capacity=200,  # MWh
    round_trip_efficiency=0.85
)

# Load market data
market = MarketData(region='DE', start_date='2023-01-01', end_date='2023-12-31')

# Run optimization
optimizer = Optimizer(battery, market)
results = optimizer.optimize_dispatch()

# Analyze results
print(f"Annual Revenue: €{results.annual_revenue:,.0f}")
print(f"NPV (10 years): €{results.npv_10yr:,.0f}")
```

## Features

### Technical Modeling
- Physics-based battery models
- Efficiency curve calculations
- Cycle and calendar degradation
- Thermal constraints
- Performance validation

### Financial Analysis
- CAPEX and OPEX modeling
- Multiple financing structures
- Cash flow analysis
- Risk metrics and sensitivity
- Tax and depreciation modeling

### Market Integration
- ENTSO-e Transparency Platform API
- Multiple EU/CEE market support
- Cross-border trading
- Ancillary service markets
- Regulatory compliance

### Optimization
- Linear programming optimization
- Multiple revenue streams
- Scenario analysis
- Stochastic optimization
- Real-time dispatch

## Documentation

- [Project Plan](PROJECT_PLAN.md) - Comprehensive project planning document
- [Project Structure](PROJECT_STRUCTURE.md) - Architecture and organization
- [API Documentation](docs/api/) - Detailed API reference
- [Tutorials](notebooks/tutorials/) - Step-by-step guides
- [Examples](notebooks/examples/) - Real-world use cases

## Project Status

This project is currently in the planning phase. See [PROJECT_PLAN.md](PROJECT_PLAN.md) for detailed task breakdown and timeline.

### Current Phase: Foundation (Weeks 1-2)
- [x] Project planning and structure
- [ ] Parameter schema definition
- [ ] Project setup and configuration

### Upcoming Phases
- **Core Modeling** (Weeks 3-5): Technical and financial modeling
- **Data Integration & Optimization** (Weeks 6-8): Market data and optimization
- **User Interface & Documentation** (Weeks 9-10): Tutorials and reporting
- **Testing & Deployment** (Weeks 11-12): Testing and release preparation

## Contributing

We welcome contributions! Please see our [Contributing Guidelines](docs/developer_guide/contributing.md) for details.

### Development Setup

```bash
# Clone the repository
git clone https://github.com/your-org/BESS-EU-CEE-Modeling-Toolkit.git
cd BESS-EU-CEE-Modeling-Toolkit

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
pip install -e .

# Run tests
pytest

# Format code
black bess_toolkit/
flake8 bess_toolkit/
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Citation

If you use this toolkit in your research, please cite:

```bibtex
@software{bess_eu_cee_toolkit,
  title={BESS EU/CEE Modeling Toolkit},
  author={Your Organization},
  year={2024},
  url={https://github.com/your-org/BESS-EU-CEE-Modeling-Toolkit}
}
```

## Support

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/your-org/BESS-EU-CEE-Modeling-Toolkit/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/BESS-EU-CEE-Modeling-Toolkit/discussions)

## Acknowledgments

This toolkit builds upon the excellent work of the open-source energy modeling community and incorporates insights from European electricity market experts.

---

*For more information about the project planning and development approach, see [PROJECT_PLAN.md](PROJECT_PLAN.md).*