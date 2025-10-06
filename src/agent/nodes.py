from src.config.settings import settings
from src.utils.prompts import SIMILAR_MOVIES_PROMPT, PREFERENCE_MOVIES_PROMPT, COLLECT_PREFERENCES_PROMPT
from src.agent.state import MovieRecommenderState
from langchain_core.messages import SystemMessage

def collect_initial_input(state: MovieRecommenderState) -> MovieRecommenderState:
  """Collect initial input from user - either movie title or preference indicator."""
  print("\n" + "="*60)
  print("Let's find the perfect movie for you!")
  print("="*60)

  user_input = input("\n🎬 Enter a movie title for similar recommendations\n   OR type 'help' for preference-based recommendations: ").strip()

  state["user_input"] = user_input
  state["rejected_movies"] = []
  state["history"] = []
  state["iteration"] = 0

  return state

def determine_recommendation_type(state: MovieRecommenderState) -> MovieRecommenderState:
  """Determine whether to do similar or preference-based recommendations."""
  user_input = state["user_input"].lower()

  # Check if user wants preference-based recommendations
  if user_input in ["help", "recommend", "suggest", "preferences", "pref"]:
    state["recommendation_type"] = "preference"
  else:
    # Treat as movie title for similar recommendations
    state["recommendation_type"] = "similar"
    state["movie"] = state["user_input"]

  return state

def route_to_next_node(state: MovieRecommenderState) -> str:
  """Route to the appropriate node based on recommendation type."""
  if state["recommendation_type"] == "preference":
    return "collect_preferences"
  else:
    return "suggest_similar_movies"

def collect_preferences(state: MovieRecommenderState) -> MovieRecommenderState:
  """Collect preferences from user in natural language and extract structured data."""
  print("\n📝 Tell me what kind of movie you're looking for...\n")
  print("Examples:")
  print("  • 'A sci-fi thriller from the 2010s with a dark vibe'")
  print("  • 'Korean romantic comedy that's feel-good'")
  print("  • 'Action movies like John Wick with Keanu Reeves'")
  print("  • 'Classic 90s drama with emotional depth'\n")

  user_description = input("✍️  Your movie preferences: ").strip()

  # Use AI to extract structured preferences from natural language
  extraction_prompt = COLLECT_PREFERENCES_PROMPT.format(user_description=user_description)

  llm = settings.get_llm()
  response = llm.invoke([SystemMessage(content=extraction_prompt)])
  extracted_text = response.content.strip()

  # Parse the extracted preferences
  preferences = {"description": user_description}

  # Try to extract structured fields from AI response
  for line in extracted_text.split('\n'):
    if ':' in line:
      key, value = line.split(':', 1)
      key = key.strip().lower().replace(' ', '_')
      value = value.strip()
      if value and value.lower() not in ['none', 'n/a', 'not specified']:
        preferences[key] = value

  state["preferences"] = preferences
  return state

def suggest_similar_movies(state: MovieRecommenderState) -> MovieRecommenderState:
  """Suggest movies similar to the given movie title."""
  movie_title = state["movie"]
  rejected = state.get("rejected_movies", [])
  iteration = state.get("iteration", 0)

  # Build prompt with rejection context
  if rejected:
    rejection_context = f"\n\nIMPORTANT: The user has already rejected these movies, DO NOT recommend them again:\n{', '.join(rejected)}\n\nSuggest 5 different movies."
    prompt = SIMILAR_MOVIES_PROMPT.format(movie_title=movie_title) + rejection_context
  else:
    prompt = SIMILAR_MOVIES_PROMPT.format(movie_title=movie_title)

  llm = settings.get_llm()
  response = llm.invoke([SystemMessage(content=prompt)])
  feedback = response.content.strip()

  # Parse movie list
  movies = [
    line.lstrip('- ').strip()
    for line in feedback.split('\n')
    if line.strip().startswith('-')
  ]

  state["recommended_movies"] = movies
  state["iteration"] = iteration + 1

  # Add to history
  history = state.get("history", [])
  state["history"] = history + movies

  return state

def suggest_preference_movies(state: MovieRecommenderState) -> MovieRecommenderState:
  """Suggest movies based on user preferences."""
  preferences = state["preferences"]
  rejected = state.get("rejected_movies", [])
  iteration = state.get("iteration", 0)

  # Build preference description
  pref_desc = ", ".join([f"{k}: {v}" for k, v in preferences.items()])

  # Build prompt with rejection context
  prompt = PREFERENCE_MOVIES_PROMPT.format(preferences=pref_desc)

  if rejected:
    rejection_context = f"\n\nIMPORTANT: The user has already rejected these movies, DO NOT recommend them again:\n{', '.join(rejected)}\n\nSuggest 5 completely different movies."
    prompt += rejection_context

  llm = settings.get_llm()
  response = llm.invoke([SystemMessage(content=prompt)])
  feedback = response.content.strip()

  # Parse movie list
  movies = [
    line.lstrip('- ').strip()
    for line in feedback.split('\n')
    if line.strip().startswith('-')
  ]

  state["recommended_movies"] = movies
  state["iteration"] = iteration + 1

  # Add to history
  history = state.get("history", [])
  state["history"] = history + movies

  return state

def collect_feedback(state: MovieRecommenderState) -> MovieRecommenderState:
  """Collect user feedback on recommendations."""
  print("\n🎉 Here are your recommended movies:")
  print("="*60)
  for i, movie in enumerate(state["recommended_movies"], 1):
    print(f"{i}. {movie}")
  print("="*60)

  feedback = input("\n💭 Do you like these recommendations? (yes/no/more): ").strip().lower()

  if feedback in ["yes", "y"]:
    state["accepted"] = True
  elif feedback in ["no", "n", "more", "m"]:
    state["accepted"] = False
    # Add current recommendations to rejected list
    rejected = state.get("rejected_movies", [])
    state["rejected_movies"] = rejected + state["recommended_movies"]
  else:
    # Default to accepting
    state["accepted"] = True

  return state

def should_continue(state: MovieRecommenderState) -> str:
  """Determine if we should continue with more recommendations."""
  if state.get("accepted", False):
    return "end"

  # Limit iterations to prevent infinite loops
  if state.get("iteration", 0) >= 5:
    print("\n⚠️ Reached maximum recommendation iterations.")
    return "end"

  print("\n🔄 Generating new recommendations...\n")

  # Route back to appropriate suggestion node
  if state["recommendation_type"] == "similar":
    return "suggest_similar_movies"
  else:
    return "suggest_preference_movies"