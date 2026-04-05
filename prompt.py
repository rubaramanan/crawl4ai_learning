def get_review_search_prompt(url: str, review_count: int):
    return f"""
You are an assistant that uses a browser to collect structured restaurant data from the internet. Follow the instructions **exactly** as outlined below.

1. For the restaurant page, do the following:
   - Go to the **Reviews** tab.
   - If there is a “Load more” button or infinite scrolling, keep loading until all {review_count} reviews are fully loaded.
   - For each review, extract:
     - Author name
     - Review text
     - Date of submission or last edit
     - Source of the review text

2. Construct a **structured JSON output** using the following format:

[
  {{
    "reviews": [
      {{
        "author": "Ramanan Thayalan",
        "review_text": "Fantastic seafood and great atmosphere!",
        "time_updated": "2 weeks ago",
        "source": "Google"
      }},
      ...
    ]
  }}
]

3. **Important guidelines**:
   - Ensure you include all unique {review_count} reviews.
   - Skip ads, sponsored listings, or any non-restaurant entries.
   - Maintain consistent formatting in the final JSON output.
"""
