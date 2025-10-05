from typing import TypedDict, List, Optional, Dict, Any

class SimilarMovieState(TypedDict):
  """Model for storing movie recommendation details for the provided movie."""
  recommended_movies: List[str]  # List of recommended movie titles
  history: List[str]  # List of previously recommended movies
  accepted: bool  # Whether the user accepted the recommendations
  movie: str  # Specific movie title

# TODO: Add another state to switch between similar movies and preference-based recommendations
class PreferredMovieRecommenderState(TypedDict):
  """Model for storing movie recommendation details."""
  preferences: Dict[str, Any] # e.g. {"genre": "sci-fi", "mood": "fun"}
  recommended_movies: List[str]  # List of recommended movie titles
  history: List[str]  # List of previously recommended movies
  accepted: bool  # Whether the user accepted the recommendations