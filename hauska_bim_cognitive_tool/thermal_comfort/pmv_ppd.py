"""
PMV/PPD Calculation Module

This module implements the Predicted Mean Vote (PMV) and Predicted Percentage 
Dissatisfied (PPD) calculations based on Fanger's equations and ASHRAE 55 standards.
"""

import numpy as np
import pandas as pd
from typing import Union, Tuple, Optional
from loguru import logger

from .config import ThermalComfortConfig


def calculate_pmv(t_air: Union[float, np.ndarray],
                  rh: Union[float, np.ndarray],
                  air_speed: Union[float, np.ndarray] = 0.1,
                  mrt: Union[float, np.ndarray] = None,
                  clothing: float = 0.5,
                  metabolic_rate: float = 1.0) -> Union[float, np.ndarray]:
    """
    Calculate Predicted Mean Vote (PMV) using Fanger's equation.
    
    Args:
        t_air: Air temperature in °C
        rh: Relative humidity in %
        air_speed: Air speed in m/s (default: 0.1)
        mrt: Mean radiant temperature in °C (default: assume = t_air)
        clothing: Clothing insulation in clo (default: 0.5)
        metabolic_rate: Metabolic rate in met (default: 1.0)
    
    Returns:
        PMV value(s) - typically ranges from -3 (cold) to +3 (hot)
    """
    
    # Handle missing MRT by assuming it equals air temperature
    if mrt is None:
        mrt = t_air
        logger.debug("MRT not provided, assuming MRT = air temperature")
    
    # Convert inputs to numpy arrays for vectorized operations
    t_air = np.asarray(t_air)
    rh = np.asarray(rh)
    air_speed = np.asarray(air_speed)
    mrt = np.asarray(mrt)
    
    # Convert to Kelvin
    t_air_k = t_air + 273.15
    mrt_k = mrt + 273.15
    
    # Calculate water vapor pressure (Pa)
    p_sat = 611.21 * np.exp((18.678 - t_air / 234.5) * t_air / (257.14 + t_air))
    p_a = rh / 100.0 * p_sat
    
    # Calculate clothing surface temperature (iterative solution)
    # Initial guess
    t_clo = t_air + 0.1
    
    # Iterate to find clothing surface temperature
    for _ in range(10):  # Maximum 10 iterations
        t_clo_prev = t_clo.copy()
        
        # Calculate heat transfer coefficients
        h_c = 2.38 * np.abs(t_clo - t_air) ** 0.25
        h_c = np.maximum(h_c, 12.1 * np.sqrt(air_speed))
        
        # Calculate f_clo (clothing area factor)
        f_clo = 1.0 + 0.2 * clothing
        
        # Calculate clothing surface temperature
        t_clo = (35.7 - 0.028 * metabolic_rate * 58.15 - 
                0.155 * clothing * (3.96e-8 * f_clo * ((t_clo + 273.15) ** 4 - (mrt_k ** 4)) + 
                                   f_clo * h_c * (t_clo - t_air)))
        
        # Check convergence
        if np.all(np.abs(t_clo - t_clo_prev) < 0.01):
            break
    
    # f_clo already calculated in the iteration loop above
    
    # Calculate PMV using Fanger's equation
    pmv = (0.303 * np.exp(-0.036 * metabolic_rate * 58.15) + 0.028) * (
        metabolic_rate * 58.15 - 
        3.05e-3 * (5733 - 6.99 * metabolic_rate * 58.15 - p_a) - 
        0.42 * (metabolic_rate * 58.15 - 58.15) - 
        1.7e-5 * metabolic_rate * 58.15 * (5867 - p_a) - 
        0.0014 * metabolic_rate * 58.15 * (34 - t_air) - 
        3.96e-8 * f_clo * ((t_clo + 273.15) ** 4 - (mrt_k ** 4)) - 
        f_clo * h_c * (t_clo - t_air)
    )
    
    return pmv


def calculate_ppd(pmv: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
    """
    Calculate Predicted Percentage Dissatisfied (PPD) from PMV.
    
    Args:
        pmv: Predicted Mean Vote value(s)
    
    Returns:
        PPD value(s) in percentage (0-100%)
    """
    pmv = np.asarray(pmv)
    ppd = 100 - 95 * np.exp(-0.03353 * pmv**4 - 0.2179 * pmv**2)
    return ppd


def classify_comfort_band(pmv: Union[float, np.ndarray], 
                         config: ThermalComfortConfig = None) -> Union[str, np.ndarray]:
    """
    Classify PMV values into comfort bands according to ASHRAE 55.
    
    Args:
        pmv: PMV value(s)
        config: Thermal comfort configuration (uses default if None)
    
    Returns:
        Comfort band classification(s)
    """
    if config is None:
        config = ThermalComfortConfig()
    
    pmv = np.asarray(pmv)
    
    # Vectorized classification
    bands = np.full_like(pmv, "unknown", dtype=object)
    
    bands[pmv >= -0.5] = "comfortable"
    bands[pmv >= 0.5] = "slightly_warm"
    bands[pmv >= 1.0] = "warm"
    bands[pmv >= 2.0] = "hot"
    
    bands[pmv < -0.5] = "slightly_cool"
    bands[pmv < -1.0] = "cool"
    bands[pmv < -2.0] = "cold"
    
    return bands if pmv.ndim > 0 else bands.item()


def calculate_thermal_comfort_metrics(df: pd.DataFrame,
                                    config: ThermalComfortConfig = None) -> pd.DataFrame:
    """
    Calculate comprehensive thermal comfort metrics for a DataFrame.
    
    Args:
        df: DataFrame with columns ['t_air_c', 'rh_pct', 'air_speed_ms', 'mrt_c']
        config: Thermal comfort configuration
    
    Returns:
        DataFrame with PMV, PPD, and comfort band columns added
    """
    if config is None:
        config = ThermalComfortConfig()
    
    # Calculate PMV and PPD
    pmv = calculate_pmv(
        t_air=df['t_air_c'],
        rh=df['rh_pct'],
        air_speed=df.get('air_speed_ms', config.air_speed),
        mrt=df.get('mrt_c', None),
        clothing=config.clothing,
        metabolic_rate=config.metabolic_rate
    )
    
    ppd = calculate_ppd(pmv)
    comfort_band = classify_comfort_band(pmv, config)
    
    # Add results to DataFrame
    result_df = df.copy()
    result_df['pmv'] = pmv
    result_df['ppd_pct'] = ppd
    result_df['comfort_band'] = comfort_band
    result_df['clo'] = config.clothing
    result_df['met'] = config.metabolic_rate
    
    return result_df


def calculate_space_rollups(df: pd.DataFrame) -> dict:
    """
    Calculate space-level rollup statistics for thermal comfort analysis.
    
    Args:
        df: DataFrame with thermal comfort metrics
    
    Returns:
        Dictionary with rollup statistics
    """
    rollups = {
        'mean_pmv': df['pmv'].mean(),
        'median_pmv': df['pmv'].median(),
        'pmv_iqr': df['pmv'].quantile(0.75) - df['pmv'].quantile(0.25),
        'mean_ppd': df['ppd_pct'].mean(),
        'worst_hour_pmv': df['pmv'].max() if df['pmv'].max() > abs(df['pmv'].min()) else df['pmv'].min(),
        'comfort_percentage': (df['comfort_band'] == 'comfortable').mean() * 100,
        'sample_count': len(df)
    }
    
    return rollups
