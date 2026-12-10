# AI Tools Popularity

A beginner-friendly analysis of 48 AI tools and their monthly usage from 2024 to 2025.
The dataset's `Rating` field is used as the popularity score; rating and user count
are treated as separate measures.

## Run

1. Keep `ai_tools_popularity.csv` in this folder.
2. Install the required libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run the project:

   ```bash
   python main.py
   ```

The program answers which tools have the highest ratings and user counts, which
categories have the highest average users per tool, and whether user count and
rating are associated. It also recommends tools with above-average ratings and
above-median user counts.

It saves four simple charts, a tool summary CSV, and a statistics text file
in `outputs/`:

- `users_by_tool.png` — bar chart of the top 10 tools by average users
- `preferred_categories.png` — pie chart of category usage share
- `monthly_usage_by_tool.png` — line chart for the five most-used tools
- `users_vs_popularity.png` — scatter plot comparing users and rating

The category chart compares average users per tool, so categories with more listed
tools do not automatically rank higher in the statistics just because they have
more tools. The summary CSV still includes all 48 tools. The pie chart shows share
of summed tool users, not unique people.
