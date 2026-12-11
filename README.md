## Charts Generated

### 1. Top 10 AI Tools by Average Users (Bar Chart)
![Top 10 AI Tools](outputs/users_by_tool.png)

### 2. AI Category Distribution (Pie Chart)
![Category Distribution](outputs/preferred_categories.png)

### 3. Monthly Total Usage Trend (Line Chart)
![Monthly Usage Trend](outputs/monthly_usage_by_tool.png)

### 4. Users vs Popularity Rating (Scatter Plot)
![Users vs Popularity](outputs/users_vs_popularity.png)

### 5. Chatbots Only Comparison (Bar Chart)
![Chatbots Only](outputs/chatbots_only.png)

### 6. Top 5 Tools Monthly Trend (Multi-line Chart)
![Top 5 Trend](outputs/top5_monthly_trend.png)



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


# AI Pulse: Data Analysis and Visualization of Popular AI Tools Using Python

A beginner-friendly data analysis project that explores the usage and popularity of AI tools using Python, Pandas and Matplotlib.

## Objectives

- Find the most used AI tools
- Compare AI tool categories
- Study monthly usage trends
- Check the relationship between users and popularity rating

## Dataset

File: `ai_tools_popularity.csv`

| Column | Description |
|---|---|
| Date | Month of observation |
| Tool_Name | Name of the AI tool |
| Category | Type of tool (Chatbot, Coding, Writing, etc.) |
| Users | Monthly users |
| Rating | Popularity score |

- 480 records: 20 tools x 24 months (Jan 2024 to Dec 2025)
- Note: The dataset is sample/illustrative data created for learning purposes.

## Technologies Used

- Python 3
- Pandas
- Matplotlib

## Project Structure

```
AI_Pulse_Project/
├── ai_tools_popularity.csv
├── main.py
├── README.md
└── outputs/
    ├── users_by_tool.png
    ├── preferred_categories.png
    ├── monthly_usage_by_tool.png
    ├── users_vs_popularity.png
    ├── chatbots_only.png
    └── top5_monthly_trend.png
```

## How to Run

1. Install the required libraries:

```
pip install pandas matplotlib
```

2. Keep `main.py` and `ai_tools_popularity.csv` in the same folder.

3. Run the program:

```
python main.py
```

4. Charts are saved in the `outputs` folder.

## Charts Generated

| # | Chart | Type |
|---|---|---|
| 1 | Top 10 AI Tools by Average Users | Bar chart |
| 2 | AI Category Distribution | Pie chart |
| 3 | Monthly Total Usage Trend | Line chart |
| 4 | Users vs Popularity Rating | Scatter plot |
| 5 | Chatbots Only Comparison | Bar chart |
| 6 | Top 5 Tools Monthly Trend | Multi-line chart |

## Key Findings

- Chatbots are the most popular AI category.
- Total AI tool usage increases over time.
- Most used tool: ChatGPT.

## Future Scope

- Use a real-world dataset (for example, from Kaggle)
- Add more tools and categories
- Build an interactive dashboard

## Author

Your Name
MCA Project


