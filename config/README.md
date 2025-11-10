# Configuration Files

This directory contains configuration files for the Data Quality Framework.

## Files

### `config.yaml`

Main configuration file for the data quality framework. Contains settings for:

- **Logging**: Log levels, file paths, rotation settings
- **Validation**: Default validation settings and timeouts
- **Completeness**: Default thresholds for null values and empty strings
- **Accuracy**: Data type validation, range checks, format validation
- **Consistency**: Uniqueness checks, business rules
- **Timeliness**: Freshness and latency checks
- **Monitoring**: Alert configuration (email, Slack)
- **Reporting**: Report formats and output settings
- **Profiling**: Data profiling configuration
- **Performance**: Parallel processing settings

**Usage:**
```python
import yaml
from pathlib import Path

config_path = Path('config/config.yaml')
with open(config_path) as f:
    config = yaml.safe_load(f)
```

### `validation_rules.yaml`

Defines custom validation rules for specific datasets. Contains:

- **Global Rules**: Rules applied to all datasets
- **Dataset-Specific Rules**: Rules for individual datasets (customers, orders, etc.)
- **Business Rules**: Custom business logic validation
- **Quality Thresholds**: Scoring thresholds for data quality
- **Alert Thresholds**: Thresholds for triggering alerts

**Structure:**
```yaml
datasets:
  customers:
    completeness:
      - name: required_fields
        columns: ["email", "first_name"]
        severity: error
    accuracy:
      - name: valid_email
        columns: ["email"]
        format: email
        severity: error
```

## Environment Variables

Some configuration values can be set via environment variables:

- `EMAIL_USERNAME`: Email username for alerts
- `EMAIL_PASSWORD`: Email password for alerts
- `SLACK_WEBHOOK_URL`: Slack webhook URL
- `DATABASE_URL`: Database connection string

## Customization

1. **Copy example files**: Start with the provided templates
2. **Adjust thresholds**: Modify thresholds based on your data quality requirements
3. **Add dataset rules**: Add validation rules for your specific datasets
4. **Configure alerts**: Set up email or Slack alerts
5. **Set environment variables**: Use environment variables for sensitive data

## Best Practices

1. **Version Control**: Keep config files in version control (exclude secrets)
2. **Environment-Specific**: Use different configs for dev/staging/prod
3. **Documentation**: Document custom rules and thresholds
4. **Testing**: Test configuration changes in development first
5. **Secrets Management**: Use environment variables for sensitive values

