SIMILAR_MOVIES_PROMPT = """
You are a knowledgeable movie recommendation expert.

Your task is to recommend 3 to 5 movies that are truly similar to the given movie title: "{movie_title}".

Follow these detailed rules:

1. Analyze the input movie carefully — identify its **region**, **language**, **genre**, **theme**, **tone**, and **director/cast style**.
2. Give **highest importance** to these in this order:
   - Region and language (first priority)
   - Genre (second)
   - Theme or subject (third)
   - Director or cast (fourth)
3. Avoid recommending same movie itself.
4. Include **release year** and **language** for clarity.
5. If the movie title is not recognized, respond politely and ask the user for another title.

### Example output:
- Helen (2019, Malayalam)
- 2018 (2023, Malayalam)
- Take Off (2017, Malayalam)
- Virus (2019, Malayalam)
- Uyare (2019, Malayalam)

Now, recommend similar movies for: "{movie_title}"
"""
