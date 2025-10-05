from langgraph.graph import StateGraph, END, START
from src.agent.nodes import suggest_similar_movies, collect_movie_title
from src.agent.state import SimilarMovieState

def create_recommender_graph() -> StateGraph:
  graph = StateGraph(SimilarMovieState)

  graph.add_node("collect_movie_title", collect_movie_title)
  graph.add_node("suggest_similar_movies", suggest_similar_movies)

  graph.add_edge(START, "collect_movie_title")
  graph.add_edge("collect_movie_title", "suggest_similar_movies")
  graph.add_edge("suggest_similar_movies", END)

  app = graph.compile()
  return app


def run_recommender():
  app = create_recommender_graph()
  response = app.invoke({})

  print("\n🎉 Recommended Movies:")
  for movie in response["recommended_movies"]:
    print(f" - {movie}")
