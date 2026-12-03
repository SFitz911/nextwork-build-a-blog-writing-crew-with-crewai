"""Builds the blog crew from the two YAML files without CrewAI's project decorators: I read the YAML myself,
make one Agent per entry, and chain the tasks so each one sees the output of the one before it."""
import os
from pathlib import Path

import yaml
from crewai import LLM, Agent, Crew, Process, Task

HERE = Path(__file__).resolve().parent
ORDER = ["researcher", "writer", "editor", "social_media_manager"]   # who works, in sequence
JOBS = ["find_facts", "draft_post", "polish_post", "promote_post"]    # what they do, same order


def local_llm():
    # A small local model through Ollama: no key, no spend. Set MODEL to swap it.
    return LLM(model=os.environ.get("MODEL", "ollama/qwen2.5:1.5b"),
               base_url=os.environ.get("OLLAMA_HOST", "http://localhost:11434"), temperature=0.4)


def build(topic: str) -> Crew:
    people = yaml.safe_load((HERE / "config/agents.yaml").read_text())
    jobs = yaml.safe_load((HERE / "config/tasks.yaml").read_text())
    llm = local_llm()
    agents = {name: Agent(llm=llm, verbose=True, **people[name]) for name in ORDER}
    tasks, previous = [], []
    for name, job in zip(ORDER, JOBS):
        spec = dict(jobs[job])
        out = spec.pop("output_file", None)
        t = Task(description=spec["description"].format(topic=topic), expected_output=spec["expected_output"].format(topic=topic),
                 agent=agents[name], context=list(previous), output_file=out)
        tasks.append(t); previous = [t]
    return Crew(agents=list(agents.values()), tasks=tasks, process=Process.sequential, verbose=True)
