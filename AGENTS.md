# Billfold Labs profile repository contributor instructions

This repository is the GitHub profile of Billfold Labs. Its page and brand kit arrive in a
later change. App code belongs in each app's own repository.

- Set up with `flox activate`.
- Checks run locally with Bellows. After `git fetch origin main`, run
  `bellows verify --repository Billfold-Labs/.github --base origin/main --head HEAD --mode head --profile local`.
  There is no hosted CI, and nothing here may need a paid service.
- Add no hosted workflows.
- `LICENSE` is the official PolyForm Shield 1.0.0 text with a Required Notice line. Keep it
  unedited apart from that line.
- Use conventional commits without attribution footers. Never commit credentials.
