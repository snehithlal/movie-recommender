from typing import TypedDict, List, Optional, Dict, Any

class MovieRecommenderState(TypedDict):
  """Unified state for movie recommendation system."""
  # User input
  user_input: str  # Initial user input (movie title or preference indicator)
  recommendation_type: str  # "similar" or "preference"

  # For similar movie recommendations
  movie: Optional[str]  # Specific movie title for similar recommendations

  # For preference-based recommendations
  preferences: Dict[str, Any]  # e.g. {"genre": "sci-fi", "language": "english", "year": "2020s"}

  # Common fields
  recommended_movies: List[str]  # Current batch of recommended movie titles
  rejected_movies: List[str]  # Movies the user rejected
  history: List[str]  # All previously recommended movies
  accepted: bool  # Whether the user accepted the recommendations
  iteration: int  # Number of recommendation iterations