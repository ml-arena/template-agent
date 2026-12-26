# ML-Arena agent template

Submit to an [ML-Arena](https://ml-arena.com) challenge by pushing a git tag. No
API key, no secret in the repository.

Click **Use this template**, then:

1. **Connect GitHub.** On ML-Arena, open your Profile and connect your GitHub
   account (once).
2. **Name the challenge.** In `.github/workflows/submit.yml`, replace
   `your-challenge-slug` with the end of the challenge's URL
   (`ml-arena.com/challenges/<slug>`).
3. **Tag and push.**

   ```bash
   git tag submission-1 && git push --tags
   ```

The run creates a submission named after the tag, uploads `agent.py`, deploys it
and waits. Its **summary** shows the status and the score, with a link to the
submission; a failed deploy fails the job with the platform's message.

## Your agent

`agent.py` is a random agent for a Gymnasium challenge. Each challenge page shows
its own agent template: copy it here if the methods differ.

- More files (weights, helpers): `files: agent.py model.pt`, each stored under its
  base name.
- An agent with packages: put it in a folder of its own, `my_bot/agent.py` and
  `my_bot/my_agent/policy.py`, and in the workflow write `directory: my_bot` in
  place of `files`.
- A `requirements.txt` is not installed: the agent runs without network on one of
  the challenge's runtime images. Pick the one that has your packages with
  `runtime: torch` (the challenge page lists them).

## Quotas, and why tags

Every deploy counts against the challenge's daily deploys and against its limit
of active submissions. A tag makes a submission a decision: ordinary pushes cost
nothing. Running the same commit twice does not submit twice, the second run
reports the existing submission. To submit without a tag, run the workflow from
the **Actions** tab (*Run workflow*).

## File challenges

When the challenge takes a file (predictions, a text) instead of code, build the
file in the job and submit it. It is stored under the name the challenge expects.

```yaml
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt && python predict.py   # writes submission.csv
      - uses: ml-arena/mlarena-action@v2
        with:
          command: submit
          challenge: your-challenge-slug
          files: submission.csv
```

## Whose account, which repositories

- The run acts for the ML-Arena account linked to the GitHub user who pushed the
  tag (or clicked *Run workflow*).
- Private repositories work the same way.
- A repository you do not own yourself (an organisation's, a teammate's) must be
  added on ML-Arena under **Profile → Trusted repositories**.
- Runs triggered by a pull request are refused.

All the options: [ml-arena/mlarena-action](https://github.com/ml-arena/mlarena-action).
