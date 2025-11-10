# Data Quality Framework

A comprehensive data quality framework for validating, monitoring, and ensuring data reliability across your data pipelines. Built with Python, Great Expectations, and designed for integration with Airflow, dbt, and cloud data platforms.

## 🎯 Features

- **Comprehensive Validation Rules**: Pre-built validations for common data quality checks
- **Great Expectations Integration**: Leverage Great Expectations for advanced data profiling
- **Custom Validation Rules**: Easy-to-extend framework for custom business rules
- **Automated Monitoring**: Continuous data quality monitoring with alerting
- **Multi-Database Support**: Works with PostgreSQL, MySQL, SQL Server, BigQuery, Redshift
- **Data Profiling**: Automatic data profiling and statistics generation
- **Anomaly Detection**: Detect data anomalies and outliers
- **Reporting**: Generate data quality reports and dashboards
- **Integration Ready**: Easy integration with Airflow, dbt, and CI/CD pipelines

## 📋 Prerequisites

- Python 3.8+
- Access to data sources (PostgreSQL, MySQL, BigQuery, etc.)
- (Optional) Great Expectations for advanced profiling

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/deepapanicker/data-quality-framework.git
cd data-quality-framework
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up configuration

```bash
cp config/config.example.yaml config/config.yaml
# Edit config.yaml with your database connections
```

## 📁 Project Structure

```
data-quality-framework/
├── src/
│   ├── validators/          # Validation rule implementations
│   │   ├── completeness.py
│   │   ├── accuracy.py
│   │   ├── consistency.py
│   │   └── timeliness.py
│   ├── profilers/           # Data profiling modules
│   │   ├── basic_profiler.py
│   │   └── great_expectations_profiler.py
│   ├── monitors/            # Monitoring and alerting
│   │   ├── quality_monitor.py
│   │   └── alert_manager.py
│   ├── reporters/           # Reporting modules
│   │   ├── html_reporter.py
│   │   └── json_reporter.py
│   └── utils/              # Utility functions
├── config/                  # Configuration files
│   ├── config.yaml
│   └── validation_rules.yaml
├── tests/                   # Unit and integration tests
├── examples/                # Example usage scripts
├── reports/                 # Generated quality reports
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### Basic Usage

```python
from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator
from src.profilers.basic_profiler import BasicProfiler

# Initialize validators
completeness_validator = CompletenessValidator()
accuracy_validator = AccuracyValidator()

# Run validations
results = completeness_validator.validate(
    data=your_dataframe,
    rules=['not_null', 'no_empty_strings']
)

# Profile data
profiler = BasicProfiler()
profile = profiler.profile(your_dataframe)
```

### Using with Airflow

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from src.monitors.quality_monitor import QualityMonitor

def run_data_quality_check(**context):
    monitor = QualityMonitor()
    results = monitor.run_quality_checks(
        table_name='customer_table',
        rules_config='config/validation_rules.yaml'
    )
    
    if not results['passed']:
        raise ValueError(f"Data quality checks failed: {results['errors']}")

# Add to your DAG
quality_check = PythonOperator(
    task_id='data_quality_check',
    python_callable=run_data_quality_check,
    dag=dag,
)
```

## 📊 Validation Rules

### Completeness Checks
- Not Null: Ensures required fields are not null
- No Empty Strings: Validates string fields are not empty
- Record Count: Validates expected record counts

### Accuracy Checks
- Data Type Validation: Ensures correct data types
- Range Validation: Validates numeric ranges
- Format Validation: Validates email, phone, date formats
- Referential Integrity: Validates foreign key relationships

### Consistency Checks
- Uniqueness: Ensures unique constraints
- Business Rules: Validates custom business logic
- Cross-Table Consistency: Validates relationships across tables

### Timeliness Checks
- Freshness: Validates data is up-to-date
- Latency: Monitors data pipeline latency

## 🔧 Configuration

### Validation Rules Configuration

Edit `config/validation_rules.yaml`:

```yaml
tables:
  customers:
    completeness:
      - column: customer_id
        rule: not_null
      - column: email
        rule: not_null
    accuracy:
      - column: email
        rule: email_format
      - column: age
        rule: range
        min: 0
        max: 150
    consistency:
      - column: customer_id
        rule: unique
    timeliness:
      - rule: freshness
        max_age_hours: 24
```

## 📈 Monitoring

### Continuous Monitoring

```python
from src.monitors.quality_monitor import QualityMonitor

monitor = QualityMonitor()
monitor.start_monitoring(
    tables=['customers', 'orders', 'products'],
    check_interval=3600,  # Check every hour
    alert_on_failure=True
)
```

### Alerting

Configure alerts in `config/config.yaml`:

```yaml
alerts:
  email:
    enabled: true
    recipients:
      - data-team@company.com
  slack:
    enabled: true
    webhook_url: https://hooks.slack.com/services/...
  pagerduty:
    enabled: false
```

## 📝 Reports

Generate data quality reports:

```python
from src.reporters.html_reporter import HTMLReporter

reporter = HTMLReporter()
reporter.generate_report(
    validation_results=results,
    output_path='reports/quality_report.html'
)
```

## 🧪 Testing

```bash
# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/

# Run with coverage
pytest --cov=src tests/
```

## 🔌 Integration Examples

### With dbt

```yaml
# dbt_project.yml
models:
  data_quality:
    +post-hook: "python scripts/run_quality_checks.py"
```

### With Great Expectations

```python
from src.profilers.great_expectations_profiler import GXProfiler

profiler = GXProfiler()
expectation_suite = profiler.create_expectation_suite(
    dataframe=df,
    suite_name='customer_expectations'
)
```

## 📚 Examples

See `examples/` directory for:
- Basic validation example
- Airflow integration example
- Custom validation rules
- Monitoring setup
- Report generation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

## 👤 Author

**Deepa Govinda Panicker**

- GitHub: [@deepapanicker](https://github.com/deepapanicker)
- Portfolio: [deepapanicker.com](https://deepapanicker.com)

