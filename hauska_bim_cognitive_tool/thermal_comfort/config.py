"""
Thermal Comfort Configuration and Assumptions

This module defines the configuration parameters and default assumptions
for thermal comfort calculations based on ASHRAE 55 standards.
"""

from dataclasses import dataclass
from typing import Dict, Any
import uuid
from datetime import datetime


@dataclass
class ThermalComfortConfig:
    """Configuration class for thermal comfort calculations."""
    
    # ASHRAE 55 Comfort Bands
    COMFORT_BANDS = {
        "comfortable": (-0.5, 0.5),
        "slightly_warm": (0.5, 1.0),
        "warm": (1.0, 2.0),
        "hot": (2.0, float('inf')),
        "slightly_cool": (-1.0, -0.5),
        "cool": (-2.0, -1.0),
        "cold": (-float('inf'), -2.0)
    }
    
    # Data Quality Thresholds
    MIN_COVERAGE_DAYS = 7
    MAX_MISSING_PERCENTAGE = 10.0
    
    # Default Assumptions (Assumption Pack v0)
    DEFAULT_CLOTHING = 0.5  # clo (typical office clothing)
    DEFAULT_METABOLIC_RATE = 1.0  # met (sedentary activity)
    DEFAULT_AIR_SPEED = 0.1  # m/s (still air)
    
    def __init__(self, 
                 clothing: float = None,
                 metabolic_rate: float = None,
                 air_speed: float = None,
                 mrt_handling: str = "assume_air_temp"):
        """
        Initialize thermal comfort configuration.
        
        Args:
            clothing: Clothing insulation in clo units
            metabolic_rate: Metabolic rate in met units
            air_speed: Air speed in m/s
            mrt_handling: How to handle missing MRT data
        """
        self.clothing = clothing or self.DEFAULT_CLOTHING
        self.metabolic_rate = metabolic_rate or self.DEFAULT_METABOLIC_RATE
        self.air_speed = air_speed or self.DEFAULT_AIR_SPEED
        self.mrt_handling = mrt_handling
        
        # Generate unique identifiers for this configuration
        self.assumption_pack_version = "v0.1"
        self.data_path_version = "v0.1"
        self.run_id = str(uuid.uuid4())
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary for serialization."""
        return {
            "clothing": self.clothing,
            "metabolic_rate": self.metabolic_rate,
            "air_speed": self.air_speed,
            "mrt_handling": self.mrt_handling,
            "assumption_pack_version": self.assumption_pack_version,
            "data_path_version": self.data_path_version,
            "run_id": self.run_id,
            "created_at": self.created_at
        }
    
    def get_comfort_band(self, pmv: float) -> str:
        """Get comfort band classification for a given PMV value."""
        for band_name, (min_val, max_val) in self.COMFORT_BANDS.items():
            if min_val <= pmv < max_val:
                return band_name
        return "unknown"


# Default configuration instance
DEFAULT_ASSUMPTIONS = ThermalComfortConfig()

# CSV/API Schema Definition
THERMAL_COMFORT_SCHEMA = [
    "project_id",
    "space_id", 
    "space_name",
    "ts_start",
    "ts_end",
    "t_air_c",
    "rh_pct",
    "air_speed_ms",
    "mrt_c",
    "clo",
    "met",
    "pmv",
    "ppd_pct",
    "comfort_band",
    "sample_count",
    "data_quality_flag",
    "data_path_version",
    "run_id"
]
