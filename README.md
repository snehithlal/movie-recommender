# Movie Recommender

## Installation 🚀

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd movie-recommender
```

2. **Create virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

Create a `.env` file in the root directory:

```env
# Choose your provider (openai or anthropic)
MODEL_PROVIDER=openai

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4-turbo-preview

# OR Anthropic Configuration
# MODEL_PROVIDER=anthropic
# ANTHROPIC_API_KEY=your_anthropic_api_key_here
# MODEL_NAME=claude-3-5-sonnet-20241022
```

## Usage 💻

### Basic Usage

Run the movie recommender agent:

```bash
python main.py
```
