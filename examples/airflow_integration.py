"""
Airflow Integration Example

This example shows how to integrate data quality checks
into an Apache Airflow DAG.
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Example Airflow DAG code (commented for reference)
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator
from src.monitors.quality_monitor import QualityMonitor


default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'data_quality_checks',
    default_args=default_args,
    description='Data Quality Validation DAG',
    schedule_interval='@daily',
    catchup=False,
)


def run_data_quality_checks(**context):
    '''Run data quality checks on a table'''
    import pandas as pd
    from sqlalchemy import create_engine
    
    # Load data from database
    engine = create_engine('postgresql://user:pass@localhost/db')
    query = "SELECT * FROM customers WHERE updated_at >= CURRENT_DATE - INTERVAL '1 day'"
    data = pd.read_sql(query, engine)
    
    # Initialize validators
    completeness_validator = CompletenessValidator()
    accuracy_validator = AccuracyValidator()
    
    # Run completeness checks
    completeness_result = completeness_validator.validate(
        data,
        rules=['not_null', 'column_presence'],
        config={
            'not_null_columns': ['customer_id', 'email'],
            'required_columns': ['customer_id', 'email', 'name']
        }
    )
    
    # Run accuracy checks
    accuracy_result = accuracy_validator.validate(
        data,
        rules=['email_format', 'range'],
        config={
            'email_columns': ['email'],
            'range_rules': {
                'age': {'min': 0, 'max': 120}
            }
        }
    )
    
    # Fail task if validation fails
    if not completeness_result['passed'] or not accuracy_result['passed']:
        errors = completeness_result['errors'] + accuracy_result['errors']
        raise ValueError(f"Data quality checks failed: {errors}")
    
    # Log success
    print("✅ All data quality checks passed")
    return {
        'completeness': completeness_result,
        'accuracy': accuracy_result
    }


# Define task
quality_check_task = PythonOperator(
    task_id='run_data_quality_checks',
    python_callable=run_data_quality_checks,
    dag=dag,
)
"""

def print_example():
    """Print the example DAG code"""
    print("=" * 60)
    print("Airflow Integration Example")
    print("=" * 60)
    print()
    print("Save this code as a DAG file in your Airflow dags/ directory:")
    print()
    print(__doc__)


if __name__ == '__main__':
    print_example()

