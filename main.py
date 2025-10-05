#!/usr/bin/env python3
"""
Movie Recommender - AI-Powered Movie Recommendation System
Main entry point for running movie recommendations
"""

from src.config.settings import settings

def main():
    """Main function to start the movie recommendation process."""

    # Check for API keys
    if not settings.OPENAI_API_KEY and not settings.ANTHROPIC_API_KEY:
        print("❌ Error: No API key found!")
        print("\nPlease set up your .env file with either:")
        print("  OPENAI_API_KEY=your_key_here")
        print("  or")
        print("  ANTHROPIC_API_KEY=your_key_here")
        print("\nYou can also specify MODEL_PROVIDER (openai or anthropic)")
        return

    print("\n" + "="*80)
    print("🚀 Welcome to Movie Recommender!")
    print("="*80)

    # Get movie parameters
    print("\nPlease provide the movie details:\n")

    try:
        """Start the recommendation process."""

    except KeyboardInterrupt:
        print("\n\n⚠️ interrupted by user.")
        print("Goodbye! 👋")
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()