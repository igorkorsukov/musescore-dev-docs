# GitHub Apps

## musescore-ci

The `musescore-ci` GitHub App is installed for the entire organization.

| Name | Storage |
| --- | --- |
| `MUSESCORE_CI_APP_PRIVATE_KEY` | Secret |
| `MUSESCORE_CI_APP_ID` | Variable |

Each use generates a new token.

The token is valid for one hour. In a long-running job, retrieve the token immediately before use, not at the start of the job.
