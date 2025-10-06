SIMILAR_MOVIES_PROMPT = """You are a movie recommendation expert.

The user enjoyed watching: {movie_title}

Please recommend 5 similar movies that they would likely enjoy. For each movie, provide:
- The movie title and year
- A brief explanation of why it's similar

Format your response as a list with each movie on a new line starting with a dash (-).

Example format:
- Interstellar (2014) - Epic space exploration with similar themes of time and family
- The Prestige (2006) - Complex narrative structure and mind-bending plot twists
"""

PREFERENCE_MOVIES_PROMPT = """You are a movie recommendation expert.

Based on the user's preferences, recommend 5 movies that match their criteria.

Preferences: {preferences}

For each movie, provide:
- The movie title and year
- The title and description should be in english
- A brief explanation of why it matches their preferences

Format your response as a list with each movie on a new line starting with a dash (-).
"""

COLLECT_PREFERENCES_PROMPT = """Help the user articulate their movie preferences by asking relevant questions about:
- Genre preferences
- Mood or vibe they're looking for
- Time period or era
- Language preferences
- Favorite actors or directors
- Any specific themes or topics they enjoy

Be conversational and friendly."""