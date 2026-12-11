from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ---------- Setup ----------
DATA_FILE = Path(__file__).parent / "ai_tools_popularity.csv"
OUTPUT_DIR = Path(__file__).parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

data = pd.read_csv(DATA_FILE)
data["Date"] = pd.to_datetime(data["Date"])
data = data.dropna()

# Users ko millions mein convert karo (padhne mein aasaan)
data["Users_M"] = data["Users"] / 1_000_000

# Har tool ka average
tool_summary = data.groupby("Tool_Name").agg(
    Average_Users=("Users_M", "mean"),
    Average_Rating=("Rating", "mean"),
    Category=("Category", "first"),
)

# ---------- Chart 1: Top 10 Tools ----------
top_10 = tool_summary["Average_Users"].nlargest(10).sort_values()

plt.figure(figsize=(10, 6))
bars = plt.barh(top_10.index, top_10.values, color="steelblue")
plt.bar_label(bars, fmt="%.1f M", padding=3)      # bar ke saamne value
plt.title("Top 10 AI Tools by Average Monthly Users")
plt.xlabel("Average Users (Millions)")
plt.ylabel("AI Tool")
plt.xlim(0, top_10.max() * 1.15)                  # label ke liye jagah
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "users_by_tool.png", dpi=120)
plt.show()
plt.close()

# ---------- Chart 2: Category Distribution ----------
category_users = (
    tool_summary.groupby("Category")["Average_Users"].sum().sort_values(ascending=False)
)
percent = category_users / category_users.sum() * 100

plt.figure(figsize=(9, 6))
plt.pie(
    category_users,
    autopct=lambda p: f"{p:.1f}%" if p >= 4 else "",   # chhote slice ka text hide
    startangle=90,
    pctdistance=0.8,
)
legend_labels = [f"{c} ({p:.1f}%)" for c, p in zip(category_users.index, percent)]
plt.legend(legend_labels, title="Category", loc="center left", bbox_to_anchor=(1, 0.5))
plt.title("AI Tool Category Distribution (by Users)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "preferred_categories.png", dpi=120)
plt.show()
plt.close()

# ---------- Chart 3: Monthly Usage Trend ----------
monthly_usage = data.groupby("Date")["Users_M"].sum()

plt.figure(figsize=(11, 5))
plt.plot(monthly_usage.index, monthly_usage.values, marker="o", color="darkorange")
plt.title("Monthly Total Usage of AI Tools")
plt.xlabel("Month")
plt.ylabel("Total Users (Millions)")
plt.xticks(monthly_usage.index[::2],                       # har 2 mahine ka label
           [d.strftime("%b %Y") for d in monthly_usage.index[::2]],
           rotation=45)
plt.grid(linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_usage_by_tool.png", dpi=120)
plt.show()
plt.close()

# ---------- Chart 4: Users vs Popularity ----------
plt.figure(figsize=(10, 6))
plt.scatter(tool_summary["Average_Users"], tool_summary["Average_Rating"],
            color="teal", s=60)

# Har point par tool ka naam
for name, row in tool_summary.iterrows():
    plt.annotate(name, (row["Average_Users"], row["Average_Rating"]),
                 xytext=(4, 4), textcoords="offset points", fontsize=8)

plt.title("AI Tools: Average Users vs Popularity Rating")
plt.xlabel("Average Users (Millions)")
plt.ylabel("Average Rating")
plt.grid(linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "users_vs_popularity.png", dpi=120)
plt.show()
plt.close()

# ---------- Chart 5: Chatbots Only ----------
chatbots = tool_summary[tool_summary["Category"] == "Chatbot"]["Average_Users"].sort_values()

plt.figure(figsize=(8, 5))
bars = plt.barh(chatbots.index, chatbots.values, color="mediumpurple")
plt.bar_label(bars, fmt="%.1f M", padding=3)
plt.title("Chatbots: Average Monthly Users")
plt.xlabel("Average Users (Millions)")
plt.xlim(0, chatbots.max() * 1.15)
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chatbots_only.png", dpi=120)
plt.show()
plt.close()

# ---------- Chart 6: Top 5 Tools Monthly Trend ----------
top_5_names = tool_summary["Average_Users"].nlargest(5).index
top_5_data = data[data["Tool_Name"].isin(top_5_names)]
trend = top_5_data.pivot(index="Date", columns="Tool_Name", values="Users_M")

plt.figure(figsize=(11, 6))
for tool in trend.columns:
    plt.plot(trend.index, trend[tool], marker="o", markersize=3, label=tool)
plt.title("Monthly Usage Trend of Top 5 AI Tools")
plt.xlabel("Month")
plt.ylabel("Users (Millions)")
plt.xticks(trend.index[::2],
           [d.strftime("%b %Y") for d in trend.index[::2]],
           rotation=45)
plt.legend(title="AI Tool")
plt.grid(linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top5_monthly_trend.png", dpi=120)
plt.show()
plt.close()

# ---------- FULL DASHBOARD ----------
fig, axes = plt.subplots(2, 3, figsize=(20, 11))
fig.suptitle("AI Pulse: AI Tools Analysis Dashboard", fontsize=20, fontweight="bold")

# 1. Top 10 tools
ax = axes[0, 0]
bars = ax.barh(top_10.index, top_10.values, color="steelblue")
ax.bar_label(bars, fmt="%.0f M", padding=2, fontsize=8)
ax.set_title("Top 10 Tools by Average Users")
ax.set_xlabel("Users (Millions)")
ax.set_xlim(0, top_10.max() * 1.2)

# 2. Category distribution
ax = axes[0, 1]
ax.pie(category_users, labels=category_users.index,
       autopct=lambda p: f"{p:.0f}%" if p >= 5 else "",
       startangle=90, textprops={"fontsize": 8})
ax.set_title("Category Distribution")

# 3. Monthly total usage
ax = axes[0, 2]
ax.plot(monthly_usage.index, monthly_usage.values, marker="o", color="darkorange")
ax.set_title("Monthly Total Usage")
ax.set_ylabel("Users (Millions)")
ax.tick_params(axis="x", rotation=45)
ax.grid(linestyle="--", alpha=0.4)

# 4. Users vs rating
ax = axes[1, 0]
ax.scatter(tool_summary["Average_Users"], tool_summary["Average_Rating"],
           color="teal", s=50)
ax.set_title("Users vs Popularity Rating")
ax.set_xlabel("Average Users (Millions)")
ax.set_ylabel("Average Rating")
ax.grid(linestyle="--", alpha=0.4)

# 5. Chatbots only
ax = axes[1, 1]
bars = ax.barh(chatbots.index, chatbots.values, color="mediumpurple")
ax.bar_label(bars, fmt="%.0f M", padding=2, fontsize=8)
ax.set_title("Chatbots: Average Users")
ax.set_xlabel("Users (Millions)")
ax.set_xlim(0, chatbots.max() * 1.2)

# 6. Top 5 trend
ax = axes[1, 2]
for tool in trend.columns:
    ax.plot(trend.index, trend[tool], label=tool)
ax.set_title("Top 5 Tools Monthly Trend")
ax.set_ylabel("Users (Millions)")
ax.tick_params(axis="x", rotation=45)
ax.legend(fontsize=8)
ax.grid(linestyle="--", alpha=0.4)

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(OUTPUT_DIR / "dashboard.png", dpi=120)
plt.show()
plt.close()

# ---------- Basic Information ----------
print("\n===== AI TOOLS ANALYSIS =====")
print("Total Records:", len(data))
print("Total AI Tools:", data["Tool_Name"].nunique())
print("Total Categories:", data["Category"].nunique())

print("\nAverage Users by Tool (Millions):")
print(tool_summary["Average_Users"].sort_values(ascending=False).round(1))

print("\nHighest Rated Tool:", tool_summary["Average_Rating"].idxmax())
print("Most Used Tool:", tool_summary["Average_Users"].idxmax())
print("\nAll five charts saved successfully!")
