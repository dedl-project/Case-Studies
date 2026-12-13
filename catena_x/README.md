# Catena-X

This folder describes Catena-X, the data space of the automotive value chain, as an example instance.
The description was modeled from the Catena-X standards and the Tractus-X reference implementations, i.e., the EDC connector 0.13.0, the Digital Twin Registry 0.13.0, the Industry Core Hub and the Tractus-X SDK.
The `_comment` fields name the source of individual statements, e.g., a Helm chart value.

| Layer | Content |
|---|---|
| Architecture | four participants: the Catena-X Automotive Network e.V. (governance), Cofinity-X (operating company with the core services), and the fictional Supplier 0815 (data provider) and OEM 4711 (data consumer). 19 technical elements, e.g., portal, identity providers, credential issuer, discovery services, connectors, wallets and the digital twin registry, and the dependencies between them |
| Processes | six processes with their tasks along the retrieval of Industry Core data: set up contract offers, offer a part type twin, find the manufacturer, negotiate access, look up the twin and fetch the submodel. The onboarding is only named |
| Integration | 18 endpoints with their request and response schemas, and 143 parameter mappings, including ODRL policies as JSON constants |

## Files

| File | Content |
|---|---|
| `catena_x_architecture.jsonld` | the description |
| `catena_x.generated.arazzo.yaml` | Arazzo workflows of the six processes with tasks |

## Validation

With DEDL-O 1.0.1, the validator reports neither violations nor warnings.
The description uses one term that DEDL-O does not define, `dedl:ApiKey`, which the management API of the connector needs.

The Arazzo workflows were generated from the root of this repository with

```
python ../dedl/arazzo/dedl2arazzo.py catena_x/catena_x_architecture.jsonld -o catena_x/catena_x.generated.arazzo.yaml
```

## Limitations

- Supplier 0815, OEM 4711 and their addresses are fictional, and the core services have no addresses, since these are specific to the operating company.
- Only one aspect (PartTypeInformation) and only the successful path are modeled.
- Addresses that are only known at runtime, e.g., from the EDR or the Discovery Finder, are bound statically, because DEDL-O cannot take an address from process data.
- The retrieval is split into several processes, because a process cannot call another process.
- The onboarding is only named, since it consists mainly of forms and manual checks rather than API calls.
