# The measured run

The table under [Measured](../README.md#measured) comes from this run. The brief is made up: [brief.md](brief.md). The words the agent got: [prompt.txt](prompt.txt).

| 22 December 2026, Claude Sonnet 5.5 | Turns | Text the agent writes | Cost | Time |
| :--- | ---: | ---: | ---: | ---: |
| 1.0.0 | 14 | 15,976 tokens | $0.437 | 162 s |
| 2.0.0, first run | 10 | 3,071 tokens | $0.137 | 81 s |
| 2.0.0, second run | 8 | 2,923 tokens | $0.123 | 79 s |

The cost does not fall as far as the text. Claude Code sends about 20,000 tokens of its own with every turn, and a skill can only save turns.

## Repeat it

You need [Claude Code](https://claude.com/claude-code), signed in. A run costs about $0.15 with this version. The agent may run commands without asking, so give it an empty folder:

```bash
git clone https://github.com/BrianArfi/deck-visuals && cd deck-visuals
repo=$PWD; run=$(mktemp -d); mkdir -p "$run/.claude/skills"
cp -r skills/deck-visuals "$run/.claude/skills/" && cp evals/brief.md "$run/" && cd "$run" &&
claude -p "$(cat "$repo/evals/prompt.txt")" --model claude-sonnet-5-5 --output-format json \
  --setting-sources project --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Read Write Edit Glob Grep Skill Bash" --max-turns 120 > result.json
```

`result.json` has `num_turns`, `usage.output_tokens` (the text the agent writes), `total_cost_usd` and `duration_ms`. The deck is `deck.html` next to it.

For the old version, run `git checkout v1.0.0` in a second clone and copy `skills/deck-visuals` from there.
