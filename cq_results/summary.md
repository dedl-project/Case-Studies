# Competency questions over the case studies

| CQ | Question | S3I | Catena-X |
|---|---|---|---|
| CQ1 | Which technical elements belong to data ecosystem E, and which participant operates each of them? | yes (15) | yes (19) |
| CQ2 | On which technical elements does technical element T depend, directly or transitively? | yes (41) | yes (50) |
| CQ3 | Which endpoints does technical element T expose, with HTTP method and path? | yes (13) | yes (18) |
| CQ4 | Which processes does data ecosystem E offer? | yes (6) | yes (7) |
| CQ5 | Which inputs does process P require, and which of them are optional? | yes (15) | yes (21) |
| CQ6 | Which data does a task of process P use that an earlier task produced? | yes (8) | yes (16) |
| CQ7 | Which endpoint does each service task of process P invoke? | yes (10) | yes (22) |
| CQ8 | For each field of a request that service task ST sends (path, header or body), where does its value come from: data produced earlier, a constant, or a template? | yes (33) | yes (125) |
| CQ9 | How does a service task authenticate when it calls endpoint EP: is authentication required, which scheme, and which data produced earlier carries the credential? | yes (11) | yes (24) |
| CQ10 | Which technical elements does process P call, and which technical elements could send all of these calls, i.e. depend on each of them? | yes (12) | yes (19) |
| CQ11 | Which participants does process P involve, i.e. operate a technical element that the process calls? | yes (7) | yes (10) |
| CQ12 | Which processes are affected if technical element T changes? | yes (55) | yes (93) |
| CQ13 | With which alternative results can process P end? | yes (10) | yes (9) |
| CQ14 | On which data does gateway G decide, and which data is therefore needed although no task consumes it? | yes (1) | yes (1) |
| CQ15 | Which media type and body structure does a request to endpoint EP need? | yes (26) | yes (79) |
| CQ16 | Which fields of the response of endpoint EP are read into which data of the process? | yes (10) | yes (18) |
| CQ17 | What does a new participant need to join ecosystem E: which processes it runs, which inputs it must provide itself, and which endpoints it will call and who operates them? | yes (18) | yes (27) |
| CQ18 | For each participant, which of its technical elements are called by processes, and which technical elements of other participants depend on them? | yes (7) | yes (10) |
| CQ19 | Which endpoints and technical elements are not used by any process? | yes (15) | yes (10) |
| CQ20 | Which parameter values must be transformed before sending, e.g. base64url-encoded? | yes (2) | yes (2) |
| CQ21 | Which participants receive data D in process P, e.g. personal data such as a name? | yes (26) | yes (50) |
| CQ23 | From which container image is each technical element deployed? | yes (15) | yes (4) |
| CQ28 | If container image CI is compromised, which technical elements run it, who operates them, and which processes, participants and data are affected? | yes (186) | yes (66) |
