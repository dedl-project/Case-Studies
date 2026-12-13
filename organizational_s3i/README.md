# Organizational S³I

This folder describes the Smart Systems Service Infrastructure (S³I), an IoT data ecosystem used in several research projects, as it is run by one organization.
The description was modeled from the source code and the configuration of the S³I services.
The organization is pseudonymized as Organization 4711, and the addresses are placeholders.
The description reflects the main branches of the S³I services as of August 2026.
A newer version under development links the default HMI with POST instead of PUT.

| Layer | Content |
|---|---|
| Architecture | 15 technical elements operated by Organization 4711, e.g., the S³I Manager (frontend and backend), the Config API, an AAS repository and directory, Keycloak as identity provider, a policy enforcement point with the Open Policy Agent, message brokers and databases, and the dependencies between them |
| Processes | three processes with their tasks: the sign-up of a user with the optional creation of a default HMI, storing the Authorization submodel of a Thing, and the authorization decision for an I4.0 message. Three further processes are only named |
| Integration | 13 endpoints with their request and response schemas, and 43 parameter mappings that state where each request value comes from |

## Files

| File | Content |
|---|---|
| `organizational_s3i_architecture.jsonld` | the description |
| `organizational_s3i.generated.arazzo.yaml` | Arazzo workflows of the three processes with tasks |
| `mistakes/` | six mistakes made while modeling, each re-inserted into a copy of the description, with the findings in `mistakes/results.md` |

## Validation

With DEDL-O 1.0.1, the validator reports no violations and one warning (R9).
The signing keys that the authorization process fetches are not used by a later task, because the policy enforcement point verifies the access token itself rather than by an API call.

The Arazzo workflows were generated from the root of this repository with

```
python ../dedl/arazzo/dedl2arazzo.py organizational_s3i/organizational_s3i_architecture.jsonld --openapi aas-config-api=https://config.org4711.s3i.org4711-services.de/openapi.json -o organizational_s3i/organizational_s3i.generated.arazzo.yaml
```

## Limitations

- Only the successful path of each process is modeled, not its error paths.
- Three processes, i.e., connecting further infrastructures, finding data and sharing data, are only named, without tasks.
