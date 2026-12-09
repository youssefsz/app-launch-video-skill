# Repository maintenance

Edit the portable package under `skills/app-launch-video/`. Keep repository tooling and synthetic test fixtures outside that directory. Ensure every link in the installed skill works without the checkout.

Use the contributor commands in `README.md`. If a package file is added or removed, update the allowlist in `scripts/validate.py`. Exercise rendering changes with FFmpeg and test voice changes with a real local model when available. Refer to `evals/scenarios.md` for decisions that need visual review.
