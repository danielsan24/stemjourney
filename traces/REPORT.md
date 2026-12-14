# Trace report

Generated 2026-12-13T09:48:48+00:00 by `tools/trace.py report` from `traces/events.jsonl` (2202 events) and the verdict files. How to use it: `tools/trace.py --help`.

## Minutes per stage

| stage | runs | median | longest | failed or held |
|---|---|---|---|---|
| audit | 1 | 268 | 268 | 0 |
| closing-check | 12 | 1 | 1 | 1 |
| closing-check-2 | 1 | 1 | 1 | 0 |
| en-US | 6 | 6 | 9 | 0 |
| fix | 62 | 8 | 293 | 2 |
| fix-alt | 1 | 1 | 1 | 0 |
| fix-l10n-unit | 3 | 2 | 7 | 0 |
| fixer | 11 | 6 | 17 | 0 |
| judge | 150 | 1 | 276 | 58 |
| judge-round | 9 | 3 | 14 | 6 |
| l10n-fill-units | 1 | 2 | 2 | 0 |
| l10n-fix | 58 | 2 | 19 | 0 |
| l10n-judge | 52 | 1 | 21 | 14 |
| l10n-judge-en-US | 5 | 1 | 2 | 1 |
| l10n-layout | 24 | 5 | 27 | 2 |
| l10n-master-fig | 2 | 10 | 17 | 0 |
| l10n-master-labels | 1 | 3 | 3 | 0 |
| l10n-mfx | 1 | 5 | 5 | 0 |
| l10n-mfx2 | 1 | 5 | 5 | 0 |
| l10n-revise | 75 | 3 | 28 | 0 |
| l10n-tool-fig | 1 | 18 | 18 | 0 |
| l10n-translate | 92 | 9 | 211 | 6 |
| l10n-translate-fix | 1 | 2 | 2 | 0 |
| l10n-translate-retry | 3 | 6 | 7 | 0 |
| retro | 3 | 4 | 8 | 0 |
| stage1 | 36 | 13 | 27 | 6 |
| stage2a | 30 | 14 | 276 | 0 |
| stage2a-rev | 3 | 2 | 10 | 0 |
| stage2b | 29 | 9 | 20 | 2 |
| stage2c | 23 | 6 | 261 | 0 |
| stage2c-fix | 23 | 10 | 293 | 1 |
| stage2c-review | 2 | 2 | 2 | 0 |
| stage3 | 28 | 30 | 304 | 4 |
| stage4 | 27 | 8 | 298 | 1 |

## Per episode (traced)

| id | edition | first start | last end | wall hours | agent minutes | judge rounds | result |
|---|---|---|---|---|---|---|---|
| MA-2 | en | 2026-11-27T07:27:01Z | 2026-11-27T16:48:40Z | 9.4 | 157 | 4 | ok |
| FL-1 | en | 2026-11-27T07:27:01Z | 2026-11-28T06:05:45Z | 22.6 | 737 | 9 | ok |
| FL-2 | en | 2026-11-27T07:27:02Z | 2026-12-01T19:59:11Z | 108.5 | 746 | 7 | ok |
| MA-2 | it-IT | 2026-11-27T12:55:53Z | 2026-11-27T16:48:40Z | 3.9 | 17 | 0 | ok |
| MA-2 | fr-FR | 2026-11-27T12:55:53Z | 2026-11-27T16:48:40Z | 3.9 | 10 | 0 | ok |
| MA-2 | es-ES | 2026-11-27T12:57:00Z | 2026-11-27T16:48:40Z | 3.9 | 9 | 0 | ok |
| MA-2 | de-DE | 2026-11-27T13:11:52Z | 2026-11-27T17:16:56Z | 4.1 | 211 | 1 | ok |
| FL-3 | en | 2026-11-27T16:50:16Z | 2026-12-01T19:59:11Z | 99.1 | 744 | 10 | ok |
| MA-2 | en-US | 2026-11-27T17:06:02Z | 2026-11-27T17:06:02Z | 0.0 | 0 | 0 | ok |
| FL-1 | it-IT | 2026-11-27T22:25:02Z | 2026-11-28T06:06:25Z | 7.7 | 16 | 0 | ok |
| FL-1 | fr-FR | 2026-11-27T22:25:23Z | 2026-11-28T05:55:10Z | 7.5 | 6 | 0 | ok |
| FL-1 | es-ES | 2026-11-27T22:25:53Z | 2026-11-29T20:35:21Z | 46.2 | 22 | 0 | ok |
| FL-1 | de-DE | 2026-11-27T22:26:21Z | 2026-11-29T20:34:14Z | 46.1 | 23 | 0 | ok |
| FL-1 | it | 2026-11-28T04:58:49Z | 2026-11-28T05:33:16Z | 0.6 | 14 | 0 | ok |
| FL-1 | fr | 2026-11-28T04:58:49Z | 2026-11-28T05:25:26Z | 0.4 | 18 | 0 | ok |
| FL-1 | es | 2026-11-28T04:58:49Z | 2026-11-28T05:26:40Z | 0.5 | 7 | 0 | ok |
| FL-1 | de | 2026-11-28T04:58:49Z | 2026-11-28T05:26:35Z | 0.5 | 20 | 0 | ok |
| FL-2 | it-IT | 2026-11-28T04:59:38Z | 2026-11-28T06:20:17Z | 1.3 | 15 | 0 | ok |
| FL-2 | fr-FR | 2026-11-28T04:59:50Z | 2026-11-28T06:21:10Z | 1.4 | 11 | 0 | ok |
| FL-2 | es-ES | 2026-11-28T05:11:33Z | 2026-11-28T06:25:06Z | 1.2 | 15 | 0 | ok |
| FL-2 | de-DE | 2026-11-28T05:15:22Z | 2026-11-28T06:25:53Z | 1.2 | 12 | 0 | ok |
| FL-2 | fr | 2026-11-28T05:36:36Z | 2026-11-28T05:51:02Z | 0.2 | 10 | 0 | ok |
| FL-2 | it | 2026-11-28T05:45:25Z | 2026-11-28T05:49:10Z | 0.1 | 4 | 0 | ok |
| FL-2 | es | 2026-11-28T05:45:25Z | 2026-11-28T05:50:48Z | 0.1 | 5 | 0 | ok |
| FL-2 | de | 2026-11-28T05:45:25Z | 2026-11-28T05:53:01Z | 0.1 | 8 | 0 | ok |
| FL-3 | it | 2026-11-30T13:11:08Z | 2026-11-30T13:38:00Z | 0.4 | 9 | 0 | pass |
| FL-3 | fr | 2026-11-30T13:11:08Z | 2026-11-30T13:40:53Z | 0.5 | 18 | 0 | pass |
| FL-3 | es | 2026-11-30T13:11:08Z | 2026-11-30T13:40:53Z | 0.5 | 8 | 0 | pass |
| FL-3 | de | 2026-11-30T13:11:08Z | 2026-11-30T13:38:00Z | 0.4 | 14 | 0 | pass |
| FL-3 | en-US | 2026-11-30T13:32:15Z | 2026-11-30T13:33:34Z | 0.0 | 2 | 0 | pass |
| FL-4 | en | 2026-11-30T15:15:32Z | 2026-12-12T20:21:17Z | 293.1 | 843 | 7 | ok |
| FL-5 | en | 2026-11-30T17:13:43Z | 2026-12-05T15:27:34Z | 118.2 | 473 | 4 | ok |
| MS-2 | en | 2026-11-30T17:13:43Z | 2026-12-05T20:54:33Z | 123.7 | 778 | 4 | ok |
| RUN5 | en | 2026-12-03T20:09:38Z | 2026-12-04T12:46:49Z | 16.6 | 11 | 0 | ok |
| OP-1 | en | 2026-12-03T20:18:03Z | 2026-12-05T15:11:15Z | 42.9 | 716 | 7 | ok |
| OP-2 | en | 2026-12-03T20:18:03Z | 2026-12-05T15:01:01Z | 42.7 | 444 | 5 | ok |
| AC-1 | en | 2026-12-04T07:50:21Z | 2026-12-05T20:00:53Z | 36.2 | 1246 | 4 | ok |
| AC-2 | en | 2026-12-04T07:50:21Z | 2026-12-05T20:58:30Z | 37.1 | 147 | 0 | ok |
| AC-3 | en | 2026-12-04T07:52:16Z | 2026-12-06T01:18:32Z | 41.4 | 435 | 0 | ok |
| OP-3 | en | 2026-12-04T07:52:16Z | 2026-12-10T15:54:28Z | 152.0 | 733 | 3 | ok |
| DY-1 | en | 2026-12-04T07:54:33Z | 2026-12-13T09:48:48Z | 217.9 | 426 | 3 | ok |
| FL-4 | it-IT | 2026-12-05T10:01:09Z | 2026-12-05T10:35:07Z | 0.6 | 22 | 0 | ok |
| FL-4 | fr-FR | 2026-12-05T10:01:09Z | 2026-12-05T10:35:07Z | 0.6 | 23 | 0 | ok |
| FL-4 | es-ES | 2026-12-05T10:02:28Z | 2026-12-05T10:23:37Z | 0.4 | 10 | 0 | ok |
| FL-4 | de-DE | 2026-12-05T10:03:06Z | 2026-12-05T10:36:47Z | 0.6 | 18 | 0 | ok |
| OP-2 | it-IT | 2026-12-05T10:05:12Z | 2026-12-05T10:45:58Z | 0.7 | 9 | 0 | ok |
| OP-2 | fr-FR | 2026-12-05T10:08:30Z | 2026-12-05T10:47:37Z | 0.7 | 12 | 0 | ok |
| ALL | en | 2026-12-05T10:14:30Z | 2026-12-05T10:18:33Z | 0.1 | 4 | 0 | ok |
| OP-2 | es-ES | 2026-12-05T10:15:19Z | 2026-12-05T10:45:36Z | 0.5 | 8 | 0 | ok |
| OP-2 | de-DE | 2026-12-05T10:15:19Z | 2026-12-05T10:47:14Z | 0.5 | 16 | 0 | ok |
| OP-1 | it-IT | 2026-12-05T10:15:19Z | 2026-12-05T15:04:02Z | 4.8 | 13 | 0 | ok |
| OP-1 | fr-FR | 2026-12-05T10:15:26Z | 2026-12-05T10:42:20Z | 0.4 | 10 | 0 | ok |
| OP-1 | es-ES | 2026-12-05T10:15:55Z | 2026-12-05T15:05:03Z | 4.8 | 10 | 0 | ok |
| OP-1 | de-DE | 2026-12-05T10:18:50Z | 2026-12-05T15:03:48Z | 4.7 | 11 | 0 | ok |
| FL-5 | it-IT | 2026-12-05T10:20:03Z | 2026-12-05T15:18:55Z | 5.0 | 18 | 0 | ok |
| FL-5 | fr-FR | 2026-12-05T10:23:37Z | 2026-12-05T15:26:11Z | 5.0 | 24 | 0 | ok |
| FL-5 | es-ES | 2026-12-05T10:23:37Z | 2026-12-05T15:10:51Z | 4.8 | 14 | 0 | ok |
| FL-5 | de-DE | 2026-12-05T10:33:42Z | 2026-12-05T15:24:33Z | 4.8 | 36 | 0 | ok |
| AC-1 | it-IT | 2026-12-05T15:07:42Z | 2026-12-05T20:00:21Z | 4.9 | 12 | 0 | ok |
| AC-1 | fr-FR | 2026-12-05T15:07:42Z | 2026-12-05T20:04:51Z | 5.0 | 11 | 0 | ok |
| AC-1 | es-ES | 2026-12-05T15:07:49Z | 2026-12-05T20:02:30Z | 4.9 | 8 | 0 | ok |
| AC-1 | de-DE | 2026-12-05T15:08:04Z | 2026-12-05T20:00:46Z | 4.9 | 15 | 0 | ok |
| MS-2 | it-IT | 2026-12-05T15:27:56Z | 2026-12-05T20:12:04Z | 4.7 | 24 | 0 | partial |
| MS-2 | fr-FR | 2026-12-05T15:27:56Z | 2026-12-05T20:12:32Z | 4.7 | 19 | 0 | ok |
| MS-2 | es-ES | 2026-12-05T15:27:56Z | 2026-12-05T20:54:08Z | 5.4 | 33 | 0 | ok |
| MS-2 | de-DE | 2026-12-05T15:27:56Z | 2026-12-05T20:09:24Z | 4.7 | 12 | 0 | ok |
| AC-1 | it | 2026-12-05T19:57:52Z | 2026-12-05T19:57:52Z | 0.0 | 0 | 0 |  |
| AC-1 | fr | 2026-12-05T19:57:52Z | 2026-12-05T19:57:52Z | 0.0 | 0 | 0 |  |
| AC-1 | es | 2026-12-05T19:57:52Z | 2026-12-05T19:57:52Z | 0.0 | 0 | 0 |  |
| AC-1 | de | 2026-12-05T19:57:52Z | 2026-12-05T19:57:52Z | 0.0 | 0 | 0 |  |
| MS-2 | es | 2026-12-05T20:08:00Z | 2026-12-05T20:08:00Z | 0.0 | 0 | 0 |  |
| MS-2 | fr | 2026-12-05T20:08:00Z | 2026-12-05T20:08:00Z | 0.0 | 0 | 0 |  |
| DY-2 | en | 2026-12-05T20:13:41Z | 2026-12-11T00:36:26Z | 124.4 | 144 | 2 | ok |
| AC-2 | it-IT | 2026-12-05T20:14:40Z | 2026-12-05T20:33:10Z | 0.3 | 6 | 0 | ok |
| AC-2 | fr-FR | 2026-12-05T20:14:40Z | 2026-12-05T20:51:43Z | 0.6 | 21 | 0 | ok |
| AC-2 | es-ES | 2026-12-05T20:14:40Z | 2026-12-05T20:33:43Z | 0.3 | 10 | 0 | ok |
| AC-2 | de-DE | 2026-12-05T20:14:40Z | 2026-12-05T20:36:55Z | 0.4 | 16 | 0 | ok |
| AC-3 | it-IT | 2026-12-05T20:38:33Z | 2026-12-06T01:10:49Z | 4.5 | 11 | 0 | ok |
| AC-3 | fr-FR | 2026-12-05T20:38:33Z | 2026-12-06T01:09:48Z | 4.5 | 12 | 0 | ok |
| AC-3 | es-ES | 2026-12-06T00:54:16Z | 2026-12-06T01:10:21Z | 0.3 | 11 | 0 | ok |
| AC-3 | de-DE | 2026-12-06T00:54:16Z | 2026-12-06T01:18:06Z | 0.4 | 16 | 0 | ok |
| EM-1 | en | 2026-12-10T15:22:00Z | 2026-12-11T00:47:45Z | 9.4 | 110 | 3 | ok |
| DY-3 | en | 2026-12-10T15:22:00Z | 2026-12-11T07:09:39Z | 15.8 | 115 | 3 | ok |
| DY-4 | en | 2026-12-10T15:27:52Z | 2026-12-10T19:32:03Z | 4.1 | 65 | 4 | ok |
| OP-3 | it-IT | 2026-12-10T15:29:32Z | 2026-12-10T15:52:05Z | 0.4 | 13 | 1 | ok |
| OP-3 | fr-FR | 2026-12-10T15:29:32Z | 2026-12-10T15:52:05Z | 0.4 | 13 | 1 | ok |
| OP-3 | es-ES | 2026-12-10T15:29:32Z | 2026-12-10T15:55:30Z | 0.4 | 14 | 1 | ok |
| OP-3 | de-DE | 2026-12-10T15:29:32Z | 2026-12-10T15:52:05Z | 0.4 | 13 | 1 | ok |
| DY-2 | it-IT | 2026-12-10T15:38:18Z | 2026-12-10T19:27:02Z | 3.8 | 18 | 0 | ok |
| DY-2 | fr-FR | 2026-12-10T15:38:18Z | 2026-12-10T19:25:55Z | 3.8 | 28 | 0 | ok |
| DY-2 | es-ES | 2026-12-10T15:38:18Z | 2026-12-11T00:23:19Z | 8.8 | 31 | 0 | ok |
| DY-2 | de-DE | 2026-12-10T15:38:18Z | 2026-12-10T19:40:20Z | 4.0 | 43 | 0 | ok |
| DY-5 | en | 2026-12-10T19:05:23Z | 2026-12-11T06:39:50Z | 11.6 | 98 | 3 | ok |
| DY-4 | it-IT | 2026-12-10T19:07:39Z | 2026-12-10T19:31:14Z | 0.4 | 11 | 0 | ok |
| DY-4 | fr-FR | 2026-12-10T19:07:39Z | 2026-12-10T19:31:14Z | 0.4 | 9 | 0 | ok |
| DY-4 | es-ES | 2026-12-10T19:07:39Z | 2026-12-10T19:24:56Z | 0.3 | 8 | 0 | ok |
| DY-4 | de-DE | 2026-12-10T19:07:39Z | 2026-12-10T19:24:56Z | 0.3 | 8 | 0 | ok |
| CH-1 | en | 2026-12-10T19:08:02Z | 2026-12-11T05:42:25Z | 10.6 | 78 | 3 | ok |
| BI-1 | en | 2026-12-10T19:29:30Z | 2026-12-11T07:30:35Z | 12.0 | 89 | 4 | ok |
| EM-1 | it-IT | 2026-12-10T19:32:06Z | 2026-12-11T00:34:04Z | 5.0 | 20 | 0 | ok |
| EM-1 | fr-FR | 2026-12-10T19:32:06Z | 2026-12-11T00:32:19Z | 5.0 | 17 | 0 | ok |
| EM-1 | es-ES | 2026-12-10T19:32:06Z | 2026-12-11T00:36:26Z | 5.1 | 16 | 0 | ok |
| EM-1 | de-DE | 2026-12-10T19:32:06Z | 2026-12-11T00:34:49Z | 5.0 | 16 | 0 | ok |
| CH-2 | en | 2026-12-10T19:32:29Z | 2026-12-12T03:19:52Z | 31.8 | 102 | 3 | ok |
| BI-2 | en | 2026-12-11T00:26:17Z | 2026-12-12T03:18:48Z | 26.9 | 129 | 2 | ok |
| DY-3 | it-IT | 2026-12-11T00:36:26Z | 2026-12-11T06:27:34Z | 5.9 | 101 | 0 | ok |
| DY-3 | fr-FR | 2026-12-11T00:36:26Z | 2026-12-11T06:21:07Z | 5.7 | 22 | 0 | ok |
| DY-3 | es-ES | 2026-12-11T00:36:26Z | 2026-12-11T06:08:15Z | 5.5 | 9 | 0 | ok |
| DY-3 | de-DE | 2026-12-11T00:36:26Z | 2026-12-11T06:17:34Z | 5.7 | 59 | 0 | ok |
| CH-1 | it-IT | 2026-12-11T00:47:57Z | 2026-12-11T05:21:11Z | 4.6 | 22 | 0 | ok |
| CH-1 | fr-FR | 2026-12-11T00:47:57Z | 2026-12-11T05:23:53Z | 4.6 | 24 | 0 | ok |
| CH-1 | es-ES | 2026-12-11T00:47:57Z | 2026-12-11T05:16:37Z | 4.5 | 17 | 0 | ok |
| CH-1 | de-DE | 2026-12-11T00:47:57Z | 2026-12-11T05:17:55Z | 4.5 | 18 | 0 | ok |
| DY-5 | it-IT | 2026-12-11T05:42:30Z | 2026-12-11T06:25:29Z | 0.7 | 17 | 0 | ok |
| DY-5 | fr-FR | 2026-12-11T05:42:30Z | 2026-12-11T06:24:59Z | 0.7 | 24 | 0 | ok |
| DY-5 | es-ES | 2026-12-11T05:42:30Z | 2026-12-11T06:23:31Z | 0.7 | 22 | 0 | ok |
| DY-5 | de-DE | 2026-12-11T05:42:30Z | 2026-12-11T06:24:30Z | 0.7 | 30 | 0 | ok |
| BI-1 | it-IT | 2026-12-11T06:48:16Z | 2026-12-11T07:25:50Z | 0.6 | 12 | 0 | ok |
| BI-1 | fr-FR | 2026-12-11T06:48:16Z | 2026-12-11T07:24:11Z | 0.6 | 10 | 0 | ok |
| BI-1 | es-ES | 2026-12-11T06:48:16Z | 2026-12-11T07:23:25Z | 0.6 | 17 | 0 | ok |
| BI-1 | de-DE | 2026-12-11T06:48:16Z | 2026-12-11T07:25:03Z | 0.6 | 14 | 0 | ok |
| BI-3 | en | 2026-12-11T20:22:40Z | 2026-12-12T19:13:49Z | 22.9 | 100 | 3 | ok |
| BI-4 | en | 2026-12-11T20:30:06Z | 2026-12-12T19:23:02Z | 22.9 | 82 | 1 | ok |
| BI-2 | it-IT | 2026-12-12T03:19:07Z | 2026-12-12T19:56:28Z | 16.6 | 55 | 1 | ok |
| BI-2 | fr-FR | 2026-12-12T03:19:08Z | 2026-12-12T04:19:23Z | 1.0 | 60 | 0 | ok |
| BI-2 | es-ES | 2026-12-12T03:19:08Z | 2026-12-12T03:45:26Z | 0.4 | 26 | 0 | ok |
| BI-2 | de-DE | 2026-12-12T03:19:08Z | 2026-12-12T04:16:53Z | 1.0 | 58 | 0 | ok |
| BI-2 | en-US | 2026-12-12T19:25:46Z | 2026-12-12T19:25:46Z | 0.0 | 0 | 0 | ok |
| EM-2 | en | 2026-12-12T20:04:11Z | 2026-12-13T09:39:54Z | 13.6 | 64 | 1 | fail |
| PL-1 | en | 2026-12-12T20:04:11Z | 2026-12-13T09:42:45Z | 13.6 | 71 | 1 | fail |
| LO-1 | en | 2026-12-13T09:42:45Z | 2026-12-13T09:47:40Z | 0.1 | 5 | 0 | ok |

## Findings by cause

| cause | findings | not caught before the judge | judges |
|---|---|---|---|
| brief-gap | 107 | 92 | F 24, R 14, T 10, D 8, N 7, E 7, G 6, M 6, script-review 6, C 3, reviser 3, K 3, L 2, H 2, precheck 2, Q 1, l10n-revise 1, P 1, B 1 |
| tool-gap | 68 | 63 | T 13, Q 11, R 9, D 7, F 6, reviser 6, A 4, precheck 2, H 2, L 1, P 1, C 1, l10n-precheck 1, orchestrator 1, script-review 1, M 1, B 1 |
| contract-gap | 30 | 17 | script-review 10, B 8, K 3, precheck 3, M 2, C 1, G 1, F 1, A 1 |
| spec-gap | 54 | 37 | K 14, script-review 13, B 10, P 3, precheck 3, C 3, M 2, R 2, A 1, G 1, H 1, T 1 |
| fix-regression | 34 | 34 | F 8, B 6, D 5, Q 5, P 3, K 2, N 2, precheck 1, M 1, T 1 |
| judge-conflict | 9 | 9 | D 3, H 2, E 2, B 1, C 1 |
| judge-noise | 7 | 7 | F 3, L 2, R 1, D 1 |
| one-off | 57 | 55 | D 15, R 10, K 7, T 6, M 5, Q 3, N 3, B 2, G 2, P 2, E 1, F 1 |

## Checks that do not exist yet (cause tool-gap, not caught before the judge)

- MA-2 r1 L (en): L5: trademark product name in a file name: tools/a1mini.py wrote 180 mm plates to cad/out/a1mini/ for every episode
- MA-2 r1 Q (en): try-first figure line ends 7.7 mm from the marker tip: figure overlay not placed from CAD feature points
- MA-2 r1 H (en): recall is a narrator caption not tied to the reused object, and no link-back to the builds_on episode (MA-1) on page 2
- FL-2 r1 F (en): page-2 Grown-up check lacks the spill / wet-floor line (F16) and the 'the child does' line (F17); the F checklist page-2 items are not checked by precheck required lines
- FL-1 r1 F (en): page 2: food colouring without amount, 'no chemicals' while it is in the kit, no 'do not drink'; under-3s line misses who stores the bottle caps
- FL-1 r1 Q (en): 'hole' label placed on an outside view where the hole is not visible: labels not checked against feature visibility
- FL-1 r1 P (en): release/INDEX.md session times stale against the spec (index not regenerated after stage 1 changed them); difficulty 1 not honest for 9-12
- FL-2 r1 C (en): cover art shows the cap-out tube floating high in the tank: answer-bearing state drawn before the guess; missed by the pre-review and by the orchestrator's page look
- FL-2 r1 Q (en): four figure-vs-part mismatches (from judge Q verdict)
- FL-2 r2 A (en): notes table (tools/notes_table.py) prints stock 15% infill and check_mesh grams/hours at 20% infill although the tube and caps need 100% for water-tightness: estimates understated
- MA-2 r0 l10n-precheck (fr-FR): words drawn into the comic art outside Panel.say/caption (Mira's logbook 'guess: 24', '18 made 4', signs '9-12', 'Hum Room') are not translation units and print at 8.9-9.6 pt at the 0.84 comic scale
- FL-3 r1 F (en): p2 never says children stay away from the running printer (F9); printer drawn p4 panel 6 not named as story-world hazard (F17)
- FL-2 r4 F (en): p2 younger-children line says 'pods and broken bits in a closed pot' but not out of reach of under-3s, nor that a cracked pod lets out coins; same line passed F in round 3; precheck R1 under-3s check accepted it
- FL-1 r1 T (it-IT): English figure labels 'connector', 'plastic' (scan_labels skips labels equal to a comic bubble line; lesson 41)
- FL-1 r2 T (fr-FR): words drawn into comic art (Mira's log on p5/p10: no swirl, swirl, guess, result, keep both) have no target-language line; tools/l10n.py has no unit kind for in-art comic text; MA-2 had the same kind of in-art logbook and T passed it
- FL-2 r1 H (en): Page 11 named circle 9 and the trail to 10 (week numbers) instead of 8 and 9; a fix after row H96 also drew circle 7 as a rest stop; the station check skipped passed episodes and never read the translated editions (Q-032, reported after the pass; FL-3 has the same bug)
- OP-1 r1 D (en): cover and page-4 hook draw the upside-down street picture on the same wall as the shutter hole, which contradicts straight-line light and the booklet's own ray diagrams; missed by the pre-review and the orchestrator's cover look
- OP-1 r1 R (en): page-13 science diagrams tell three window points and their spots apart by colour only (red, orange, green), so the overlap idea is lost in greyscale and for colour-blind readers; no check for colour-only encoding in figures
- OP-1 r1 Q (en): step 2-3 figures draw the paper band on the outside of the viewer sleeve (15 mm) while the CAD puts it under the 12 mm sleeve (3 mm shows): figure layering not taken from the CAD assembly
- FL-4 r1 F (en): comic panel 15 draws a child pointing a joined syringe tip at another child's face, breaking the booklet's own 'never point an open end at anyone' rule; no check compares drawn props' direction with the safety lines
- FL-5 r1 M (en): tilt values printed as bare '25' and '45' with no unit (degrees) in bubbles, guess cards and science text; no check flags a measured quantity without its unit
- MS-2 r1 A (en): tank pouring lip wall 1.05-1.39 mm normal to the surface (two cones closing in) while a code comment claims 2.0 mm; cad_check's wall percentile did not flag a water-holding wall under 1.6 mm
- OP-2 r0 F (it-IT): a new English illustration (fix-rub.svg, added by the round-2 fixer) had no alt text entry; precheck passed and only l10n.py init caught it
- MS-2 r3 B (en): spec front matter and section 8 total and Tier line still say 86.5 g / 2.56 h medium while the booklet cover, page 2 and the spec's own Heavy print line say about 99 g / 2.9 h heavy: a fixer changed the estimate in some places and not in the spec front matter
- OP-2 r0 R (de-DE): one long German word in a narrow step-grid column made the whole PDF print at about 97.5 % (body 10.7 pt, under 11 pt) and l10n.py build did not fail on it; the translator saw it by eye
- FL-4 r1 R (it-IT): translated labels overflow: fig.facts.6 cut at the page edge, p7 '×1 suppor' clipped by the box drawing, '×1 scatola' runs into the next label and out of its tile; the build's label-width notes did not fail them
- FL-5 r1 Q (it-IT): parts-strip tiles (fixed 19.5 mm) and step tag boxes are sized from the English words; translated labels overprint or are cut and a locale file cannot fix it; l10n.py does not resize them (same class as Q-015)
- AC-1 r1 T (en-US): bin/offcut/mains/round not in table
- AC-1 r1 T (en-US): British bin, offcut, mains and round were left because the word table lacked them.
- MS-2 r1 R (it-IT): Five overprinted labels: p7 tags run outside their boxes, p8 'Pieno' into the eye icon, p12 axis through the how-to label, p15 red bars cut the 'tempo' labels.
- MS-2 r1 R (es-ES): Overprinted labels: p1 warning icon covers 'modelo)', p7 tags clip bottle/tank labels, p8 bracket strikes 'Lleno'.
- AC-2 r1 R (it-IT): Localized labels collide with English geometry: p13 why-figure label clipped and crossed by a leader line, p10 tick-card border through 'grave'.
- AC-3 r1 T (de-DE): Page 10 Beleg line prints literal backslashes before the blanks in a raw-HTML unit (same as it).
- OP-3 r0 reviser (de-DE): the sun warning in comic unit c.p19.ines used the pronoun 'ihn' for the catcher; the lesson 81 safety check covers adult and grown-up units only, not safety lines spoken in comic bubbles
- OP-3 r0 reviser (it-IT): five Italian safety units lost meaning without losing a listed word: a 'must' became a question, the grown-up's action moved to the child, a finger check and a 'while you test' clause were dropped
- OP-3 r1 T (es-ES): the cover print-estimate line '(estimación del modelo…)' is clipped on the cover in Spanish; the build did not flag a clipped cover line
- OP-3 r1 T (en-US): inflected British 'tick/ticks/ticked/Tick:' survived on pages 3, 9, 10 because the en-US word table only held fixed phrases like 'Tick it'
- DY-4 r1 A (en): print_notes.md per-part grams and hours (7.9 g) contradict the model total (17.5 g each) and say 'Bridges: none' wrongly; cad_check does not compare print_notes numbers with check_mesh
- EM-1 r1 D (en): steps 13-14 have no pictures because the page had no room, step 8 shows a capsule pile and three comic panels are off-model or do not match their text
- EM-1 r1 Q (en): step-8.svg draws capsules P, F, K and R below the card instead of on it
- DY-3 r1 R (en): page-9 step pictures out of number order, a page-12 bubble covering board text and page-14 dot labels overlapping were not caught by precheck
- DY-3 r1 D (en): step pictures out of order with the results card twice on page 9, Teo missing from panel 3 and clipped board text on page 12
- DY-4 r0 reviser (es-ES): three Spanish safety units lost meaning without losing a listed word: the balcony lean-over warning, a before-the-session clause and 'within reach'; the lesson-81 check still misses clause-level losses
- DY-2 r0 reviser (es-ES): two Spanish safety units lost their negation or clause: the step-14 loop 'must not tighten' and the balcony 'lean over' warning; the lesson-81 check did not fail them
- DY-4 r1 D (it-IT): the page-14 upside-down answer line runs into Pia and hides the 4 in it and fr, and two figure labels overlap on page 8 in it; the build has no check for text that overlaps art in a localized figure
- DY-2 r0 reviser (de-DE): three German safety units (p09.02, p09.08, p14.08) lost meaning and were caught only by the reviser
- CH-1 r1 D (en): page-14 objects have no labels, step-16 arrows cross, the step-17 signal is unexplained, Mira hidden on p4
- CH-1 r1 Q (en): well A4 is drawn empty in steps 10-17 after steps 8-9 filled it
- DY-5 r1 D (en): p5 beam tips the wrong way, p7 L/R panels not shown in steps 1-2, p8 step 9 cap missing its three dots
- EM-1 r0 reviser (de-DE): German safety units lost the ventilated-room verb and the named broken parts; caught by the reviser, not by the l10n.py safety check
- BI-1 r1 A (en): focus slider has an unexplained 0.38 mm wall, below the 1.2 mm minimum wall
- BI-1 r1 Q (en): stripe frame window drawn solid black in bom and step 11/17 pictures while the CAD part has ribs across it
- EM-1 r1 T (en-US): British words left in the en-US edition: tick, rubbish, rota, bin-day, harbour (incl. comic caption); no check lists British words still present
- CH-1 r1 T (en-US): en-US word rules too broad: well names A3/A4 turned into paper sizes, and washing-up bowl became laundry-up bowl inside spill warnings
- DY-5 r1 T (en-US): British bin (verb) and tick/did you tick left in en-US; shared rows miss verb forms and phrase variants
- DY-3 r1 T (it-IT): translated figure labels clipped on p8/p10, literal '|' printed in labels whose figure does not break lines, p7 label overlap hides '×1 spiedino'; the build does not flag clipped or overlapping labels
- DY-3 r1 T (en-US): tyre/tyres and bin day/bin store left British in en-US; shared table has no tyre row and no bin-compound rows
- BI-1 r1 R (de-DE): cover line '(model estimates)' runs under the warning icon in it and de; the build does not check text against the icon box on the cover
- CH-2 r1 Q (en): hidden-surface bug in cadfig.py: trough and clip drawn as closed slabs with inner parts showing through, fill line points at a blank wall
- CH-2 r1 Q (en): CAD engraved number 5 runs into the tenon slot and cannot be read
- BI-2 r1 Q (en): step 11 picture shows a usual-way root growing sideways and read on the wrong scale; M callout on the wrong corner from a sign error in features.json
- BI-2 r1 T (it-IT): a figure that draws a phrase as two label units shares one word's unit with another figure, so the translation reads wrong in one of them
- BI-4 r1 D (it-IT): two step-figure labels overlapped each other and a cup; the clip check did not catch label-to-label overlap

## Scores under 4 per judge, from the verdict files (English panel, all rounds on disk)

| judge | verdicts | under 4 | share | in round 1 |
|---|---|---|---|---|
| A | 89 | 14 | 16 % | 7 |
| B | 109 | 43 | 39 % | 19 |
| C | 97 | 14 | 14 % | 10 |
| D | 112 | 70 | 62 % | 26 |
| E | 100 | 18 | 18 % | 10 |
| F | 148 | 30 | 20 % | 10 |
| G | 97 | 16 | 16 % | 10 |
| H | 85 | 15 | 18 % | 7 |
| K | 125 | 50 | 40 % | 21 |
| L | 127 | 9 | 7 % | 4 |
| M | 98 | 27 | 28 % | 10 |
| N | 104 | 10 | 10 % | 6 |
| P | 78 | 14 | 18 % | 11 |
| Q | 118 | 40 | 34 % | 16 |
| R | 101 | 28 | 28 % | 15 |

## Rounds on disk per item (English panel)

AC-1 3, AC-2 1, AC-3 3, BI-1 3, BI-2 2, BI-3 2, BI-4 1, CH-1 2, CH-2 3, DY-1 3, DY-2 2, DY-3 3, DY-4 2, DY-5 3, EM-1 3, EM-2 1, FL-1 7, FL-2 7, FL-3 10, FL-4 6, FL-5 3, MA-1 16, MA-2 4, MAP 7, MC-1 14, MC-2 19, MC-3 16, MS-1 21, MS-2 4, OP-1 5, OP-2 3, OP-3 4, PL-1 1, REPO 1, SET 4, TRIAL-003 1

## Lessons

90 in `traces/LESSONS.md`; 71 applied, 19 proposed.

## Retrospective

**DUE**: DY-1 finished English judging since the last retrospective. Run it before the next episode starts stage 1.
Findings filed as one-off: 57 of 366.
