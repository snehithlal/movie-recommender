from src.config.settings import settings
from src.utils.prompts import SIMILAR_MOVIES_PROMPT
from src.agent.state import SimilarMovieState
from langchain_core.messages import SystemMessage

def collect_movie_title(state: SimilarMovieState) -> SimilarMovieState:
  """Collect movie title from user input."""
  movie_title = input("🎬 Movie Title (e.g., Inception, The Matrix): ").strip()
  state["movie"] = movie_title
  return state

def suggest_similar_movies(state: SimilarMovieState):
  """Suggest movies similar to the given movie title."""
  prompt = SIMILAR_MOVIES_PROMPT.format(movie_title=state["movie"])
  llm = settings.get_llm()
  response = llm.invoke([SystemMessage(content=prompt)])
  feedback = response.content.strip()

  movies = [
    line.lstrip('- ').strip()
    for line in feedback.split('\n')
    if line.strip().startswith('-')
  ]
  state["recommended_movies"] = movies

  return state
