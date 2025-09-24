"""
Visualization Module for Thermal Comfort Analysis

This module provides plotting and visualization functions for thermal comfort
analysis results, including time series plots, distribution charts, and
comfort band visualizations.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict, List, Optional, Tuple
from loguru import logger

from .config import ThermalComfortConfig, THERMAL_COMFORT_SCHEMA


def plot_comfort_analysis(df: pd.DataFrame,
                         space_id: str = None,
                         time_column: str = 'timestamp',
                         config: ThermalComfortConfig = None) -> go.Figure:
    """
    Create comprehensive thermal comfort analysis plot.
    
    Args:
        df: DataFrame with thermal comfort data
        space_id: Specific space ID to plot (if None, plots all spaces)
        time_column: Name of the timestamp column
        config: Thermal comfort configuration
    
    Returns:
        Plotly figure with thermal comfort analysis
    """
    if config is None:
        config = ThermalComfortConfig()
    
    # Filter data if space_id is specified
    if space_id and 'space_id' in df.columns:
        df_plot = df[df['space_id'] == space_id].copy()
        title_suffix = f" - Space: {space_id}"
    else:
        df_plot = df.copy()
        title_suffix = ""
    
    # Create subplots
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=[
            f"Temperature and Humidity{title_suffix}",
            "PMV (Predicted Mean Vote)",
            "PPD (Predicted Percentage Dissatisfied)"
        ],
        vertical_spacing=0.08,
        row_heights=[0.4, 0.3, 0.3]
    )
    
    # Plot 1: Temperature and Humidity
    if 't_air_c' in df_plot.columns:
        fig.add_trace(
            go.Scatter(
                x=df_plot[time_column],
                y=df_plot['t_air_c'],
                mode='lines',
                name='Air Temperature (°C)',
                line=dict(color='red', width=2),
                yaxis='y1'
            ),
            row=1, col=1
        )
    
    if 'rh_pct' in df_plot.columns:
        fig.add_trace(
            go.Scatter(
                x=df_plot[time_column],
                y=df_plot['rh_pct'],
                mode='lines',
                name='Relative Humidity (%)',
                line=dict(color='blue', width=2),
                yaxis='y2'
            ),
            row=1, col=1
        )
    
    # Plot 2: PMV with comfort bands
    if 'pmv' in df_plot.columns:
        fig.add_trace(
            go.Scatter(
                x=df_plot[time_column],
                y=df_plot['pmv'],
                mode='lines+markers',
                name='PMV',
                line=dict(color='green', width=2),
                marker=dict(size=4)
            ),
            row=2, col=1
        )
        
        # Add comfort band annotations
        fig.add_hline(y=0.5, line_dash="dash", line_color="orange", 
                     annotation_text="Slightly Warm", row=2, col=1)
        fig.add_hline(y=-0.5, line_dash="dash", line_color="orange",
                     annotation_text="Slightly Cool", row=2, col=1)
        fig.add_hline(y=0, line_dash="dot", line_color="gray",
                     annotation_text="Neutral", row=2, col=1)
    
    # Plot 3: PPD
    if 'ppd_pct' in df_plot.columns:
        fig.add_trace(
            go.Scatter(
                x=df_plot[time_column],
                y=df_plot['ppd_pct'],
                mode='lines+markers',
                name='PPD (%)',
                line=dict(color='purple', width=2),
                marker=dict(size=4)
            ),
            row=3, col=1
        )
        
        # Add ASHRAE 55 threshold (10% PPD)
        fig.add_hline(y=10, line_dash="dash", line_color="red",
                     annotation_text="ASHRAE 55 Threshold (10%)", row=3, col=1)
    
    # Update layout
    fig.update_layout(
        title=f"Thermal Comfort Analysis{title_suffix}",
        height=800,
        showlegend=True,
        hovermode='x unified'
    )
    
    # Update y-axes
    fig.update_yaxes(title_text="Temperature (°C)", row=1, col=1, side="left")
    fig.update_yaxes(title_text="Humidity (%)", row=1, col=1, side="right")
    fig.update_yaxes(title_text="PMV", row=2, col=1)
    fig.update_yaxes(title_text="PPD (%)", row=3, col=1)
    
    return fig


def plot_comfort_distribution(df: pd.DataFrame,
                            space_id: str = None,
                            config: ThermalComfortConfig = None) -> go.Figure:
    """
    Create comfort distribution and statistics plots.
    
    Args:
        df: DataFrame with thermal comfort data
        space_id: Specific space ID to plot
        config: Thermal comfort configuration
    
    Returns:
        Plotly figure with comfort distribution analysis
    """
    if config is None:
        config = ThermalComfortConfig()
    
    # Filter data if space_id is specified
    if space_id and 'space_id' in df.columns:
        df_plot = df[df['space_id'] == space_id].copy()
        title_suffix = f" - Space: {space_id}"
    else:
        df_plot = df.copy()
        title_suffix = ""
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=[
            "PMV Distribution",
            "PPD Distribution", 
            "Comfort Band Distribution",
            "Comfort Statistics"
        ],
        specs=[[{"type": "histogram"}, {"type": "histogram"}],
               [{"type": "bar"}, {"type": "table"}]]
    )
    
    # Plot 1: PMV Distribution
    if 'pmv' in df_plot.columns:
        fig.add_trace(
            go.Histogram(
                x=df_plot['pmv'],
                nbinsx=30,
                name='PMV Distribution',
                marker_color='lightblue'
            ),
            row=1, col=1
        )
        
        # Add comfort band lines
        for band_name, (min_val, max_val) in config.COMFORT_BANDS.items():
            if min_val != float('-inf') and max_val != float('inf'):
                fig.add_vline(x=min_val, line_dash="dash", line_color="gray", row=1, col=1)
                fig.add_vline(x=max_val, line_dash="dash", line_color="gray", row=1, col=1)
    
    # Plot 2: PPD Distribution
    if 'ppd_pct' in df_plot.columns:
        fig.add_trace(
            go.Histogram(
                x=df_plot['ppd_pct'],
                nbinsx=30,
                name='PPD Distribution',
                marker_color='lightgreen'
            ),
            row=1, col=2
        )
        
        # Add ASHRAE 55 threshold
        fig.add_vline(x=10, line_dash="dash", line_color="red", 
                     annotation_text="ASHRAE 55 (10%)", row=1, col=2)
    
    # Plot 3: Comfort Band Distribution
    if 'comfort_band' in df_plot.columns:
        comfort_counts = df_plot['comfort_band'].value_counts()
        fig.add_trace(
            go.Bar(
                x=comfort_counts.index,
                y=comfort_counts.values,
                name='Comfort Bands',
                marker_color='lightcoral'
            ),
            row=2, col=1
        )
    
    # Plot 4: Comfort Statistics Table
    if 'pmv' in df_plot.columns and 'ppd_pct' in df_plot.columns:
        stats_data = _calculate_comfort_statistics(df_plot, config)
        
        fig.add_trace(
            go.Table(
                header=dict(values=['Metric', 'Value'],
                           fill_color='lightgray',
                           align='left'),
                cells=dict(values=[list(stats_data.keys()), list(stats_data.values())],
                          fill_color='white',
                          align='left')
            ),
            row=2, col=2
        )
    
    # Update layout
    fig.update_layout(
        title=f"Thermal Comfort Distribution Analysis{title_suffix}",
        height=600,
        showlegend=False
    )
    
    return fig


def plot_space_comparison(df: pd.DataFrame,
                         config: ThermalComfortConfig = None) -> go.Figure:
    """
    Create comparison plot across multiple spaces.
    
    Args:
        df: DataFrame with thermal comfort data for multiple spaces
        config: Thermal comfort configuration
    
    Returns:
        Plotly figure with space comparison
    """
    if config is None:
        config = ThermalComfortConfig()
    
    if 'space_id' not in df.columns:
        logger.warning("No space_id column found for space comparison")
        return go.Figure()
    
    # Calculate space-level statistics
    space_stats = df.groupby('space_id').agg({
        'pmv': ['mean', 'std', 'min', 'max'],
        'ppd_pct': ['mean', 'std'],
        'comfort_band': lambda x: (x == 'comfortable').mean() * 100
    }).round(2)
    
    # Flatten column names
    space_stats.columns = ['_'.join(col).strip() for col in space_stats.columns]
    space_stats = space_stats.reset_index()
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=[
            "Mean PMV by Space",
            "Mean PPD by Space",
            "Comfort Percentage by Space",
            "PMV Range by Space"
        ]
    )
    
    # Plot 1: Mean PMV
    fig.add_trace(
        go.Bar(
            x=space_stats['space_id'],
            y=space_stats['pmv_mean'],
            name='Mean PMV',
            marker_color='lightblue',
            error_y=dict(type='data', array=space_stats['pmv_std'])
        ),
        row=1, col=1
    )
    
    # Plot 2: Mean PPD
    fig.add_trace(
        go.Bar(
            x=space_stats['space_id'],
            y=space_stats['ppd_pct_mean'],
            name='Mean PPD',
            marker_color='lightgreen',
            error_y=dict(type='data', array=space_stats['ppd_pct_std'])
        ),
        row=1, col=2
    )
    
    # Plot 3: Comfort Percentage
    fig.add_trace(
        go.Bar(
            x=space_stats['space_id'],
            y=space_stats['comfort_band_<lambda>'],
            name='Comfort %',
            marker_color='lightcoral'
        ),
        row=2, col=1
    )
    
    # Plot 4: PMV Range
    fig.add_trace(
        go.Bar(
            x=space_stats['space_id'],
            y=space_stats['pmv_max'] - space_stats['pmv_min'],
            name='PMV Range',
            marker_color='lightyellow'
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        title="Thermal Comfort Comparison Across Spaces",
        height=600,
        showlegend=False
    )
    
    return fig


def _calculate_comfort_statistics(df: pd.DataFrame, 
                                config: ThermalComfortConfig) -> Dict[str, str]:
    """Calculate comfort statistics for display in table."""
    stats = {}
    
    if 'pmv' in df.columns:
        stats['Mean PMV'] = f"{df['pmv'].mean():.2f}"
        stats['PMV Std Dev'] = f"{df['pmv'].std():.2f}"
        stats['PMV Range'] = f"{df['pmv'].min():.2f} to {df['pmv'].max():.2f}"
    
    if 'ppd_pct' in df.columns:
        stats['Mean PPD'] = f"{df['ppd_pct'].mean():.1f}%"
        stats['Max PPD'] = f"{df['ppd_pct'].max():.1f}%"
    
    if 'comfort_band' in df.columns:
        comfort_pct = (df['comfort_band'] == 'comfortable').mean() * 100
        stats['Comfortable %'] = f"{comfort_pct:.1f}%"
    
    stats['Total Samples'] = str(len(df))
    
    return stats


def export_comfort_visualization(df: pd.DataFrame,
                               output_path: str,
                               space_id: str = None,
                               config: ThermalComfortConfig = None) -> None:
    """
    Export thermal comfort visualization to HTML file.
    
    Args:
        df: DataFrame with thermal comfort data
        output_path: Path to save HTML file
        space_id: Specific space ID to plot
        config: Thermal comfort configuration
    """
    # Create comprehensive analysis plot
    fig = plot_comfort_analysis(df, space_id, config)
    
    # Add distribution plot
    fig_dist = plot_comfort_distribution(df, space_id, config)
    
    # Combine plots and export
    fig.write_html(output_path)
    print(f"Thermal comfort visualization exported to: {output_path}")
