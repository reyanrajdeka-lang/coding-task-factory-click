# Coding Task Factory - Click

Automated feature-task generation for pallets/click with Harbor validation.

## Process Flow
1. Repo Clone - Clone pallets/click at stable commit
2. LLM Generates Feature - Propose 5 new features
3. Create Task Package - task.toml + tests + Dockerfile
4. Harbor Validation - nop = 0.0, oracle = 1.0
5. Keep Valid Tasks - Keep only passing tasks

## Tech Stack
Python, Harbor, Docker, Click, GitHub

## Team
Team ClickFactory Assam
