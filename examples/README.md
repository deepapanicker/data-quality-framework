# Examples

This directory contains example scripts demonstrating how to use the data quality framework.

## 📚 Available Examples

### 1. `basic_validation.py`
Basic example showing how to run completeness and accuracy validations on a dataset.

**Run:**
```bash
python examples/basic_validation.py
```

### 2. `airflow_integration.py`
Example code showing how to integrate data quality checks into Apache Airflow DAGs.

**Usage:**
- Copy the code into your Airflow DAGs directory
- Customize for your specific use case

### 3. `custom_validation_rules.py`
Demonstrates how to create and use custom validation rules beyond the built-in validators.

**Run:**
```bash
python examples/custom_validation_rules.py
```

### 4. `generate_report.py`
Shows how to generate HTML and JSON reports from validation results.

**Run:**
```bash
python examples/generate_report.py
```

This will generate:
- `reports/quality_report.html` - Visual HTML report
- `reports/quality_report.json` - Machine-readable JSON report

## 🚀 Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run an example:**
   ```bash
   python examples/basic_validation.py
   ```

3. **View generated reports:**
   ```bash
   open reports/quality_report.html
   ```

## 💡 Customization

All examples can be customized for your specific use case:
- Modify the sample data to match your schema
- Adjust validation rules and configurations
- Add custom business rules
- Integrate with your data sources

