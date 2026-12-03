import sys

from blog_crew.crew import build


def run():
    topic = " ".join(sys.argv[1:]) or "Running AI models locally with Ollama"
    result = build(topic).kickoff()
    print(result)


if __name__ == "__main__":
    run()
