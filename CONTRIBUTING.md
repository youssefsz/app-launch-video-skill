# Contributing

Keep the canonical skill under `skills/app-launch-video/`. Put instructions that apply to every edit in `SKILL.md` and device, sound or platform details in its references. Use product-neutral footage and synthetic fixtures. A production-specific color, typeface, length or camera move should remain an example.

Run the three contributor commands in the [README](README.md). Add a test for measurable changes to frame geometry, timing, model handling or packaging. For art direction changes, exercise a relevant [behavioral scenario](evals/scenarios.md) and describe what you inspected.

For a release, update the version in `pyproject.toml`, refresh `uv.lock`, document the changes and push the matching `vX.Y.Z` tag after validation. The release workflow rebuilds the installable ZIP and publishes its checksum.
