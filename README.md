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


