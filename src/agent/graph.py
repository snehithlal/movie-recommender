from langgraph.graph import StateGraph, END, START
from src.agent.nodes import (
  collect_initial_input,
  determine_recommendation_type,
  route_to_next_node,
  collect_preferences,
  suggest_similar_movies,
  suggest_preference_movies,
  collect_feedback,
  should_continue
)
from src.agent.state import MovieRecommenderState

def create_recommender_graph() -> StateGraph:
  """Create the movie recommender graph with conditional routing."""
  graph = StateGraph(MovieRecommenderState)

  # Add nodes
  graph.add_node("collect_initial_input", collect_initial_input)
  graph.add_node("determine_recommendation_type", determine_recommendation_type)
  graph.add_node("collect_preferences", collect_preferences)
  graph.add_node("suggest_similar_movies", suggest_similar_movies)
  graph.add_node("suggest_preference_movies", suggest_preference_movies)
  graph.add_node("collect_feedback", collect_feedback)

  # Add edges
  graph.add_edge(START, "collect_initial_input")
  graph.add_edge("collect_initial_input", "determine_recommendation_type")

  # Conditional edge based on user input type
  graph.add_conditional_edges(
    "determine_recommendation_type",
    route_to_next_node,
    {
      "collect_preferences": "collect_preferences",
      "suggest_similar_movies": "suggest_similar_movies"
    }
  )

  # Preference path
  graph.add_edge("collect_preferences", "suggest_preference_movies")
  graph.add_edge("suggest_preference_movies", "collect_feedback")

  # Similar movie path
  graph.add_edge("suggest_similar_movies", "collect_feedback")

  # Feedback loop
  graph.add_conditional_edges(
    "collect_feedback",
    should_continue,
    {
      "end": END,
      "suggest_similar_movies": "suggest_similar_movies",
      "suggest_preference_movies": "suggest_preference_movies"
    }
  )

  app = graph.compile()
  return app

def run_recommender():
  """Run the movie recommender system."""
  app = create_recommender_graph()
  response = app.invoke({})

  print("\n" + "="*60)
  print("✨ Final Recommendations:")
  print("="*60)
  for i, movie in enumerate(response["recommended_movies"], 1):
    print(f"{i}. {movie}")
  print("="*60)
  print("\n🎬 Enjoy your movies! 🍿")