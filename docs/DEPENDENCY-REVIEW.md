# Dependency proposal review

This project keeps Python 3.11 as the verified research environment. Browser and repository workflows operate on fictional showcase material only. Package release metadata identifies supported interpreters; only the project's notebook execution, dependency audit and other applicable checks can verify the resolved candidate.

| Proposal | Maintenance decision | Evidence |
| --- | --- | --- |
| [Checkout #8](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/pull/8) | Adopt the official checkout v7 pin across the affected workflow files, separately from application edits. | The change keeps `persist-credentials: false` and existing workflow permissions. |
| [Configure Pages #9](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/pull/9) | Adopt the official v6 pin in the existing static showcase workflow. | This does not alter the existing public artifact allowlist. |
| [Matplotlib #11](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/pull/11) | Raise the lower bound to 3.11.2 after verification. | [This release](https://pypi.org/project/matplotlib/3.11.2/) declares Python 3.11 support, and the repository exercises notebook plotting on a fictional fixture. |
| [SHAP #10](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/pull/10) | Do not adopt 0.54.1 while Python 3.11 is the supported execution baseline. | [This release](https://pypi.org/project/shap/0.54.1/) requires Python 3.12 or newer. |
| [NumPy #12](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/pull/12) | Do not require 2.5.5 while Python 3.11 remains supported. | [This release](https://pypi.org/project/numpy/2.5.5/) requires Python 3.12 or newer. The existing compatible range remains in place. |

A future interpreter upgrade should be verified separately, including notebook execution, compatibility of all resolved packages, and repeatable outputs in the documented environment. Run those checks on synthetic data before considering an authorized research reproduction. This dependency review does not approve a new release, use of clinical data, or a change to the supplied artifact rights.
