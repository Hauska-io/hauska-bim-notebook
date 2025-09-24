"""
Thermal Comfort Module for Hauska BIM Cognitive Tool

This module provides PMV/PPD thermal comfort calculations based on ASHRAE 55 standards.
It includes data validation, visualization, and integration capabilities for the
Hauska BIM platform.

Main Components:
- pmv_ppd: Core PMV/PPD calculation algorithms
- data_validation: Data quality checks and preprocessing
- visualization: Plotting and chart generation
- config: Thermal comfort parameters and assumptions
"""

from .pmv_ppd import (
    calculate_pmv, 
    calculate_ppd, 
    classify_comfort_band,
    calculate_thermal_comfort_metrics,
    calculate_space_rollups
)
from .data_validation import (
    validate_thermal_data, 
    check_data_coverage, 
    clean_thermal_data, 
    standardize_column_names,
    save_dql_entries,
    load_dql_entries,
    export_dql_summary
)
from .visualization import plot_comfort_analysis, plot_comfort_distribution, plot_space_comparison
from .config import ThermalComfortConfig, DEFAULT_ASSUMPTIONS

__version__ = "0.1.0"
__author__ = "Hauska BIM Data Science Team"

__all__ = [
    "calculate_pmv",
    "calculate_ppd", 
    "classify_comfort_band",
    "calculate_thermal_comfort_metrics",
    "calculate_space_rollups",
    "validate_thermal_data",
    "check_data_coverage",
    "clean_thermal_data",
    "standardize_column_names",
    "save_dql_entries",
    "load_dql_entries",
    "export_dql_summary",
    "plot_comfort_analysis",
    "plot_comfort_distribution",
    "plot_space_comparison",
    "ThermalComfortConfig",
    "DEFAULT_ASSUMPTIONS"
]