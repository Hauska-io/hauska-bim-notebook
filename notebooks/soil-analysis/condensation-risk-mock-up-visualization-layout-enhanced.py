import matplotlib.pyplot as plt

# Example data for visualization mock-up
materials = ["Concrete", "Brick", "Gypsum", "Insulation"]
risk_percentages = [25, 15, 40, 20]

categories = ["Walls", "Roofs", "Floors", "Ceilings"]
risk_scores = [20, 30, 50, 75]  # Walls=20%, Roofs=30%, Floors=50%, Ceilings=75%  # Example aggregated risk percentages per category

months = ["Jan", "Feb", "Mar", "Apr", "May"]
gypsum_trend = [35, 38, 42, 45, 50]

# Create figure with multiple subplots
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Pie chart - risk by material
axes[0].pie(risk_percentages, labels=materials, autopct='%1.0f%%', startangle=90)
axes[0].set_title("Risk % by Material")

# Horizontal bar chart - risk classification by category (single color + bins)
bar_color = "#8da0cb"
y_pos = range(len(categories))
axes[1].barh(y_pos, risk_scores, color=bar_color)
axes[1].set_yticks(y_pos)
axes[1].set_yticklabels(categories)
axes[1].set_xlim(0, 100)
axes[1].set_xlabel("Risk %")
axes[1].set_title("Risk Classification by Category")

# Add vertical lines to show bin thresholds (Safe, Near Threshold, At Risk)
axes[1].axvline(x=50, color="black", linestyle="--", linewidth=1)
axes[1].axvline(x=75, color="black", linestyle="--", linewidth=1)
axes[1].text(25, len(categories), "Safe (0-50%)", ha="center", va="bottom")
axes[1].text(62.5, len(categories), "Near (50-75%)", ha="center", va="bottom")
axes[1].text(87.5, len(categories), "Risk (75-100%)", ha="center", va="bottom")

# Line chart - gypsum risk trend
axes[2].plot(months, gypsum_trend, marker="o", color="#8da0cb")
axes[2].set_title("Gypsum At-Risk Trend")
axes[2].set_ylabel("% At Risk")
axes[2].set_ylim(0, 100)

plt.tight_layout()
plt.show()
