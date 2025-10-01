"""
Data Validation Module for Thermal Comfort

This module provides data quality checks and validation functions for thermal comfort calculations.
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from loguru import logger

from .config import ThermalComfortConfig


def standardize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names across different CSV files for consistency.
    
    Maps inconsistent column names to a standard schema:
    - {sensor}_avg_value -> avg_value
    - Maintains other columns as-is
    
    Args:
        df: DataFrame with potentially inconsistent column names
    
    Returns:
        DataFrame with standardized column names
    """
    standardized_df = df.copy()
    
    # Define column mapping for standardization
    column_mapping = {
        'GARG_avg_value': 'avg_value',
        'KZNA_avg_value': 'avg_value', 
        'OFFC_avg_value': 'avg_value',
        'YARD_avg_value': 'avg_value',
        'YPN_avg_value': 'avg_value',
        'YPN2_avg_value': 'avg_value',
        'YPN3_avg_value': 'avg_value',
        'bath_avg_value': 'avg_value',  # In case it exists
        'STUDY_avg_value': 'avg_value',  # Added missing STUDY sensor mapping
        'avg_value': 'avg_value'  # Already correct
    }
    
    # Also handle any other sensor-specific _avg_value columns dynamically
    for col in standardized_df.columns:
        if col.endswith('_avg_value') and col not in column_mapping:
            column_mapping[col] = 'avg_value'
            logger.info(f"Added dynamic mapping: {col} -> avg_value")
    
    # Apply column mapping
    standardized_df = standardized_df.rename(columns=column_mapping)
    
    logger.info(f"Standardized columns: {list(column_mapping.keys())} -> avg_value")
    
    return standardized_df


def validate_thermal_data(df: pd.DataFrame,
                         required_columns: List[str] = None) -> Dict[str, any]:
    """
    Validate thermal comfort data for completeness and quality.
    
    Args:
        df: DataFrame with thermal data
        required_columns: List of required column names
    
    Returns:
        Dictionary with validation results
    """
    if required_columns is None:
        required_columns = ['t_air_c', 'rh_pct']
    
    validation_results = {
        'is_valid': True,
        'errors': [],
        'warnings': [],
        'coverage_stats': {},
        'data_quality_flag': 'sufficient'
    }
    
    # Check required columns
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        validation_results['errors'].append(f"Missing required columns: {missing_columns}")
        validation_results['is_valid'] = False
    
    if not validation_results['is_valid']:
        validation_results['data_quality_flag'] = 'insufficient'
        return validation_results
    
    # Check data types and ranges
    if 't_air_c' in df.columns:
        temp_issues = _validate_temperature(df['t_air_c'])
        validation_results['errors'].extend(temp_issues['errors'])
        validation_results['warnings'].extend(temp_issues['warnings'])
    
    if 'rh_pct' in df.columns:
        rh_issues = _validate_humidity(df['rh_pct'])
        validation_results['errors'].extend(rh_issues['errors'])
        validation_results['warnings'].extend(rh_issues['warnings'])
    
    if 'air_speed_ms' in df.columns:
        air_speed_issues = _validate_air_speed(df['air_speed_ms'])
        validation_results['errors'].extend(air_speed_issues['errors'])
        validation_results['warnings'].extend(air_speed_issues['warnings'])
    
    # Check data coverage
    coverage_stats = check_data_coverage(df)
    validation_results['coverage_stats'] = coverage_stats
    
    # Determine overall data quality flag
    if validation_results['errors']:
        validation_results['is_valid'] = False
        validation_results['data_quality_flag'] = 'insufficient'
    elif coverage_stats['missing_percentage'] > ThermalComfortConfig.MAX_MISSING_PERCENTAGE:
        validation_results['data_quality_flag'] = 'insufficient'
        validation_results['warnings'].append(
            f"Missing data exceeds {ThermalComfortConfig.MAX_MISSING_PERCENTAGE}% threshold"
        )
    elif coverage_stats['consecutive_days'] < ThermalComfortConfig.MIN_COVERAGE_DAYS:
        validation_results['data_quality_flag'] = 'insufficient'
        validation_results['warnings'].append(
            f"Data coverage below {ThermalComfortConfig.MIN_COVERAGE_DAYS} days threshold"
        )
    
    return validation_results


def check_data_coverage(df: pd.DataFrame, 
                       time_column: str = 'timestamp') -> Dict[str, any]:
    """
    Check data coverage and continuity for time series data.
    
    Args:
        df: DataFrame with time series data
        time_column: Name of the timestamp column
    
    Returns:
        Dictionary with coverage statistics
    """
    if time_column not in df.columns:
        return {
            'consecutive_days': 0,
            'missing_percentage': 100.0,
            'total_records': 0,
            'time_span_days': 0,
            'gaps': []
        }
    
    # Sort by timestamp
    df_sorted = df.sort_values(time_column)
    
    # Calculate time differences (skip first row which is NaN)
    time_diffs = df_sorted[time_column].diff()
    time_diffs_clean = time_diffs.dropna()  # Remove NaN from first row
    
    # Find gaps larger than expected frequency
    expected_freq = time_diffs_clean.median()
    large_gaps = time_diffs_clean[time_diffs_clean > expected_freq * 2]
    
    # Calculate coverage statistics
    total_records = len(df)
    time_span = (df_sorted[time_column].max() - df_sorted[time_column].min()).total_seconds() / 86400
    
    # Calculate consecutive days properly
    if len(large_gaps) == 0:
        # No large gaps = continuous data
        consecutive_days = time_span
    else:
        # Has large gaps = find longest continuous segment
        consecutive_days = _find_longest_continuous_segment(df_sorted, time_diffs, expected_freq, time_column)
    
    # Calculate missing percentage based on gaps in time series
    if len(large_gaps) == 0:
        # No large gaps = perfect data (no missing records)
        missing_percentage = 0.0
    else:
        # Has large gaps = calculate based on gap duration
        total_gap_duration = large_gaps.sum().total_seconds() / 3600  # Convert to hours
        expected_records = time_span * 24  # Assuming hourly data
        missing_percentage = (total_gap_duration / expected_records * 100) if expected_records > 0 else 0
    
    return {
        'consecutive_days': consecutive_days,
        'missing_percentage': missing_percentage,
        'total_records': total_records,
        'time_span_days': time_span,
        'gaps': large_gaps.tolist() if len(large_gaps) > 0 else []
    }


def _find_longest_continuous_segment(df_sorted: pd.DataFrame, 
                                   time_diffs: pd.Series, 
                                   expected_freq: pd.Timedelta,
                                   time_column: str = 'timestamp') -> float:
    """
    Find the longest continuous segment without large gaps.
    
    Args:
        df_sorted: DataFrame sorted by timestamp
        time_diffs: Time differences between consecutive records
        expected_freq: Expected frequency between records
        time_column: Name of the timestamp column
    
    Returns:
        Length of longest continuous segment in days
    """
    if len(df_sorted) <= 1:
        return 0
    
    # Find large gaps (> 2x expected frequency)
    large_gap_indices = time_diffs[time_diffs > expected_freq * 2].index
    
    if len(large_gap_indices) == 0:
        # No gaps = entire dataset is continuous
        return (df_sorted[time_column].max() - df_sorted[time_column].min()).total_seconds() / 86400
    
    # Find longest segment between gaps
    max_segment_days = 0
    start_idx = 0
    
    for gap_idx in large_gap_indices:
        # Calculate segment length from start to gap
        segment_end = df_sorted.loc[gap_idx - 1, time_column] if gap_idx > 0 else df_sorted.iloc[0][time_column]
        segment_start = df_sorted.iloc[start_idx][time_column]
        segment_days = (segment_end - segment_start).total_seconds() / 86400
        max_segment_days = max(max_segment_days, segment_days)
        
        # Start next segment after the gap
        start_idx = gap_idx
    
    # Check final segment (from last gap to end)
    if len(large_gap_indices) > 0:
        final_segment_start = df_sorted.loc[large_gap_indices[-1], time_column]
        final_segment_end = df_sorted[time_column].max()
        final_segment_days = (final_segment_end - final_segment_start).total_seconds() / 86400
        max_segment_days = max(max_segment_days, final_segment_days)
    
    return max_segment_days


def _validate_temperature(temps: pd.Series) -> Dict[str, List[str]]:
    """Validate temperature data for reasonable ranges."""
    issues = {'errors': [], 'warnings': []}
    
    # Check for reasonable temperature ranges (-50°C to 60°C)
    if temps.min() < -50 or temps.max() > 60:
        issues['warnings'].append(f"Temperature range unusual: {temps.min():.1f}°C to {temps.max():.1f}°C")
    
    # Check for extreme values
    extreme_low = temps < -30
    extreme_high = temps > 50
    
    if extreme_low.any():
        issues['warnings'].append(f"Found {extreme_low.sum()} extremely low temperature readings (< -30°C)")
    
    if extreme_high.any():
        issues['warnings'].append(f"Found {extreme_high.sum()} extremely high temperature readings (> 50°C)")
    
    return issues


def _validate_humidity(rh: pd.Series) -> Dict[str, List[str]]:
    """Validate relative humidity data for reasonable ranges."""
    issues = {'errors': [], 'warnings': []}
    
    # Check for impossible RH values
    invalid_rh = (rh < 0) | (rh > 100)
    if invalid_rh.any():
        issues['errors'].append(f"Found {invalid_rh.sum()} invalid RH values (outside 0-100%)")
    
    # Check for unusual but possible ranges
    if rh.min() < 10:
        issues['warnings'].append(f"Very low minimum RH: {rh.min():.1f}%")
    
    if rh.max() > 95:
        issues['warnings'].append(f"Very high maximum RH: {rh.max():.1f}%")
    
    return issues


def _validate_air_speed(air_speed: pd.Series) -> Dict[str, List[str]]:
    """Validate air speed data for reasonable ranges."""
    issues = {'errors': [], 'warnings': []}
    
    # Check for negative air speeds
    negative_speed = air_speed < 0
    if negative_speed.any():
        issues['errors'].append(f"Found {negative_speed.sum()} negative air speed values")
    
    # Check for extremely high air speeds (> 5 m/s is unusual indoors)
    high_speed = air_speed > 5.0
    if high_speed.any():
        issues['warnings'].append(f"Found {high_speed.sum()} very high air speed readings (> 5 m/s)")
    
    return issues


def clean_time_gaps(df: pd.DataFrame,
                   config: ThermalComfortConfig = None,
                   time_column: str = 'timestamp',
                   max_gap_hours: float = 24.0) -> tuple[pd.DataFrame, list]:
    """
    Clean time gaps in thermal comfort data according to Tier 1 Data Cleaning Playbook.
    
    This function implements the second bullet point:
    "Time gaps: interpolate or flag; log every change"
    
    Args:
        df: DataFrame with thermal data
        config: Thermal comfort configuration
        time_column: Name of the timestamp column
        max_gap_hours: Maximum gap size to interpolate (hours)
    
    Returns:
        Tuple of (cleaned_df, dql_entries) where dql_entries is Data Quality Log
    """
    if config is None:
        config = ThermalComfortConfig()
    
    if time_column not in df.columns:
        logger.warning(f"Time column '{time_column}' not found. Skipping time gap cleaning.")
        return df.copy(), []
    
    cleaned_df = df.copy()
    dql_entries = []  # Data Quality Log entries
    
    # Sort by timestamp to ensure proper gap detection
    cleaned_df = cleaned_df.sort_values(time_column).reset_index(drop=True)
    
    # Calculate time differences
    time_diffs = cleaned_df[time_column].diff()
    time_diffs_clean = time_diffs.dropna()  # Remove NaN from first row
    
    if len(time_diffs_clean) == 0:
        logger.info("No time differences found. Skipping time gap cleaning.")
        return cleaned_df, dql_entries
    
    # Calculate expected frequency
    expected_freq = time_diffs_clean.median()
    
    # Handle edge cases where expected_freq might be 0 or very small
    if pd.isna(expected_freq) or expected_freq.total_seconds() < 1:
        logger.warning("Cannot determine expected frequency. Skipping time gap cleaning.")
        return cleaned_df, []
    
    gap_threshold = expected_freq * 2  # Gaps > 2x expected frequency
    
    # Find gaps larger than threshold
    large_gaps = time_diffs_clean[time_diffs_clean > gap_threshold]
    
    if len(large_gaps) == 0:
        logger.info("No time gaps found. Data is continuous.")
        return cleaned_df, dql_entries
    
    # Process each gap
    total_interpolated_records = 0
    
    for gap_idx in large_gaps.index:
        gap_duration = large_gaps[gap_idx]
        gap_hours = gap_duration.total_seconds() / 3600
        
        # Only interpolate gaps within max_gap_hours limit
        if gap_hours <= max_gap_hours:
            # Get timestamps before and after gap
            before_timestamp = cleaned_df.loc[gap_idx - 1, time_column]
            after_timestamp = cleaned_df.loc[gap_idx, time_column]
            
            # Validate timestamps
            if pd.isna(before_timestamp) or pd.isna(after_timestamp):
                logger.warning(f"Invalid timestamps for gap at index {gap_idx}. Skipping interpolation.")
                continue
            
            # Create new timestamps for the gap
            start_time = before_timestamp + expected_freq
            end_time = after_timestamp - expected_freq
            
            # Validate that we have a valid range
            if start_time >= end_time:
                logger.warning(f"Invalid time range for gap at {before_timestamp}. Skipping interpolation.")
                continue
                
            try:
                new_timestamps = pd.date_range(
                    start=start_time,
                    end=end_time,
                    freq=expected_freq
                )
            except (ValueError, ZeroDivisionError) as e:
                logger.warning(f"Error creating date range for gap at {before_timestamp}: {e}. Skipping interpolation.")
                continue
            
            # Create new records for interpolated timestamps
            new_records = []
            for new_ts in new_timestamps:
                new_record = {time_column: new_ts}
                
                # Interpolate sensor values for new timestamp
                for col in cleaned_df.columns:
                    if col != time_column:
                        # Only interpolate numeric columns
                        if pd.api.types.is_numeric_dtype(cleaned_df[col]):
                            # Use linear interpolation for numeric sensor values
                            before_value = cleaned_df.loc[gap_idx - 1, col]
                            after_value = cleaned_df.loc[gap_idx, col]
                            
                            # Simple linear interpolation
                            time_ratio = (new_ts - before_timestamp) / (after_timestamp - before_timestamp)
                            interpolated_value = before_value + (after_value - before_value) * time_ratio
                            new_record[col] = interpolated_value
                        else:
                            # For non-numeric columns, use forward fill (use before value)
                            new_record[col] = cleaned_df.loc[gap_idx - 1, col]
                
                new_records.append(new_record)
                
                # Log interpolation in DQL (log first numeric column as example)
                example_value = None
                for col in new_record:
                    if col != time_column and pd.api.types.is_numeric_dtype(cleaned_df[col]):
                        example_value = new_record[col]
                        break
                
                dql_entries.append({
                    'timestamp': new_ts,
                    'feature': 'time_gap_interpolation',
                    'original_value': None,
                    'cleaned_value': example_value,
                    'issue_type': 'interpolated_time_gap',
                    'gap_duration_hours': gap_hours,
                    'interpolation_method': 'linear'
                })
            
            # Insert new records into DataFrame
            if new_records:
                new_df = pd.DataFrame(new_records)
                # Insert at the correct position
                cleaned_df = pd.concat([
                    cleaned_df.iloc[:gap_idx],
                    new_df,
                    cleaned_df.iloc[gap_idx:]
                ]).reset_index(drop=True)
                
                total_interpolated_records += len(new_records)
                
                logger.info(f"Interpolated {len(new_records)} records for {gap_hours:.1f}h gap at {before_timestamp}")
        else:
            # Flag large gaps that exceed max_gap_hours
            dql_entries.append({
                'timestamp': cleaned_df.loc[gap_idx, time_column],
                'feature': 'time_gap_flag',
                'original_value': None,
                'cleaned_value': None,
                'issue_type': 'flagged_large_gap',
                'gap_duration_hours': gap_hours,
                'interpolation_method': 'none'
            })
            
            logger.warning(f"Flagged large gap of {gap_hours:.1f}h at {cleaned_df.loc[gap_idx, time_column]} (exceeds {max_gap_hours}h limit)")
    
    # Log summary
    logger.info(f"Time gap cleaning: {total_interpolated_records} records interpolated, {len(dql_entries)} DQL entries created")
    
    return cleaned_df, dql_entries


def clean_thermal_data(df: pd.DataFrame,
                      config: ThermalComfortConfig = None) -> tuple[pd.DataFrame, list]:
    """
    Clean thermal comfort data according to Tier 1 Data Cleaning Playbook.
    
    This function implements the complete Tier 1 cleaning pipeline:
    1. Time gaps: interpolate or flag; log every change
    2. RH physics bounds: keep 0–100%; cap >100 → 100; fix/clip or interpolate <0; log every change
    
    Args:
        df: DataFrame with thermal data
        config: Thermal comfort configuration
    
    Returns:
        Tuple of (cleaned_df, dql_entries) where dql_entries is Data Quality Log
    """
    if config is None:
        config = ThermalComfortConfig()
    
    # Step 1: Clean time gaps first
    cleaned_df, time_gap_dql = clean_time_gaps(df, config)
    
    # Step 2: Clean RH physics bounds
    rh_cleaned_df, rh_dql = _clean_rh_physics_bounds(cleaned_df, config)
    
    # Combine all DQL entries
    all_dql_entries = time_gap_dql + rh_dql
    
    logger.info(f"Complete data cleaning: {len(df)} -> {len(rh_cleaned_df)} records, {len(all_dql_entries)} DQL entries")
    
    return rh_cleaned_df, all_dql_entries


def _clean_rh_physics_bounds(df: pd.DataFrame,
                           config: ThermalComfortConfig) -> tuple[pd.DataFrame, list]:
    """
    Clean RH physics bounds according to Tier 1 Data Cleaning Playbook.
    
    This function implements the first bullet point:
    "RH physics bounds: keep 0–100%; cap >100 → 100; fix/clip or interpolate <0; log every change"
    
    Args:
        df: DataFrame with thermal data
        config: Thermal comfort configuration
    
    Returns:
        Tuple of (cleaned_df, dql_entries) where dql_entries is Data Quality Log
    """
    cleaned_df = df.copy()
    dql_entries = []  # Data Quality Log entries
    
    # RH Physics Bounds Cleaning
    if 'rh_pct' in cleaned_df.columns:
        # 1. Cap values > 100% to 100%
        high_rh_mask = cleaned_df['rh_pct'] > 100
        if high_rh_mask.any():
            high_rh_indices = cleaned_df[high_rh_mask].index
            for idx in high_rh_indices:
                original_value = cleaned_df.loc[idx, 'rh_pct']
                cleaned_df.loc[idx, 'rh_pct'] = 100.0
                dql_entries.append({
                    'timestamp': cleaned_df.loc[idx, 'timestamp'] if 'timestamp' in cleaned_df.columns else None,
                    'feature': 'rh_pct',
                    'original_value': original_value,
                    'cleaned_value': 100.0,
                    'issue_type': 'capped_high_rh'
                })
        
        # 2. Handle negative values (clip to 0 for now, could be interpolated later)
        low_rh_mask = cleaned_df['rh_pct'] < 0
        if low_rh_mask.any():
            low_rh_indices = cleaned_df[low_rh_mask].index
            for idx in low_rh_indices:
                original_value = cleaned_df.loc[idx, 'rh_pct']
                cleaned_df.loc[idx, 'rh_pct'] = 0.0
                dql_entries.append({
                    'timestamp': cleaned_df.loc[idx, 'timestamp'] if 'timestamp' in cleaned_df.columns else None,
                    'feature': 'rh_pct',
                    'original_value': original_value,
                    'cleaned_value': 0.0,
                    'issue_type': 'clipped_low_rh'
                })
        
        # Log RH cleaning summary
        rh_changes = len([entry for entry in dql_entries if entry['feature'] == 'rh_pct'])
        logger.info(f"RH physics bounds cleaning: {rh_changes} changes made")
    
    return cleaned_df, dql_entries


def validate_sensor_space_mapping(mapping_df: pd.DataFrame) -> Dict[str, any]:
    """
    Validate sensor to space mapping for completeness and consistency.
    
    Args:
        mapping_df: DataFrame with sensor-space mappings
    
    Returns:
        Dictionary with validation results
    """
    validation_results = {
        'is_valid': True,
        'errors': [],
        'warnings': [],
        'mapping_stats': {}
    }
    
    # Check for required columns
    required_cols = ['sensor_id', 'space_id']
    missing_cols = [col for col in required_cols if col not in mapping_df.columns]
    
    if missing_cols:
        validation_results['errors'].append(f"Missing required mapping columns: {missing_cols}")
        validation_results['is_valid'] = False
        return validation_results
    
    # Check for duplicate sensor mappings
    duplicate_sensors = mapping_df['sensor_id'].duplicated()
    if duplicate_sensors.any():
        validation_results['warnings'].append(f"Found {duplicate_sensors.sum()} duplicate sensor mappings")
    
    # Check for unmapped sensors
    unmapped_sensors = mapping_df['space_id'].isna().sum()
    if unmapped_sensors > 0:
        validation_results['warnings'].append(f"Found {unmapped_sensors} unmapped sensors")
    
    # Calculate mapping statistics
    validation_results['mapping_stats'] = {
        'total_sensors': len(mapping_df),
        'unique_spaces': mapping_df['space_id'].nunique(),
        'mapped_sensors': len(mapping_df) - unmapped_sensors,
        'duplicate_mappings': duplicate_sensors.sum()
    }
    
    return validation_results


# =============================================================================
# DQL (Data Quality Log) Management Functions
# =============================================================================

def save_dql_entries(dql_entries: list, filepath: str) -> None:
    """
    Save DQL entries to JSON file for persistence.
    
    Args:
        dql_entries: List of DQL entry dictionaries
        filepath: Path to save the JSON file
    """
    try:
        # Ensure directory exists
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        # Convert timestamps to strings for JSON serialization
        serializable_entries = []
        for entry in dql_entries:
            serializable_entry = entry.copy()
            if 'timestamp' in serializable_entry and serializable_entry['timestamp'] is not None:
                # Convert timestamp to string if it's a datetime object
                if hasattr(serializable_entry['timestamp'], 'isoformat'):
                    serializable_entry['timestamp'] = serializable_entry['timestamp'].isoformat()
            serializable_entries.append(serializable_entry)
        
        # Save to JSON file
        with open(filepath, 'w') as f:
            json.dump(serializable_entries, f, indent=2)
        
        logger.info(f"Saved {len(dql_entries)} DQL entries to {filepath}")
        
    except Exception as e:
        logger.error(f"Failed to save DQL entries to {filepath}: {e}")
        raise


def load_dql_entries(filepath: str) -> list:
    """
    Load DQL entries from JSON file.
    
    Args:
        filepath: Path to the JSON file
        
    Returns:
        List of DQL entry dictionaries
    """
    try:
        if not Path(filepath).exists():
            logger.warning(f"DQL file {filepath} does not exist. Returning empty list.")
            return []
        
        with open(filepath, 'r') as f:
            dql_entries = json.load(f)
        
        logger.info(f"Loaded {len(dql_entries)} DQL entries from {filepath}")
        return dql_entries
        
    except Exception as e:
        logger.error(f"Failed to load DQL entries from {filepath}: {e}")
        raise


def export_dql_summary(dql_entries: list, format: str = 'json') -> dict:
    """
    Export DQL summary statistics.
    
    Args:
        dql_entries: List of DQL entry dictionaries
        format: Output format ('json' or 'dict')
        
    Returns:
        Dictionary with DQL summary statistics
    """
    if not dql_entries:
        return {
            'total_entries': 0,
            'issue_types': {},
            'sensors_affected': 0,
            'summary': 'No DQL entries found'
        }
    
    # Count issue types
    issue_types = {}
    sensors_affected = set()
    
    for entry in dql_entries:
        issue_type = entry.get('issue_type', 'unknown')
        issue_types[issue_type] = issue_types.get(issue_type, 0) + 1
        
        # Extract sensor info if available (from feature or other fields)
        if 'feature' in entry and entry['feature']:
            # Try to extract sensor info from feature name
            feature = entry['feature']
            if '_' in feature:
                potential_sensor = feature.split('_')[0]
                if potential_sensor in ['bath', 'GARG', 'KZNA', 'OFFC', 'YARD', 'YPN', 'YPN2', 'YPN3']:
                    sensors_affected.add(potential_sensor)
    
    summary = {
        'total_entries': len(dql_entries),
        'issue_types': issue_types,
        'sensors_affected': len(sensors_affected),
        'sensor_list': list(sensors_affected),
        'summary': f"Found {len(dql_entries)} data quality issues across {len(sensors_affected)} sensors"
    }
    
    logger.info(f"DQL Summary: {summary['summary']}")
    return summary