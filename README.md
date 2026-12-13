# DEDL-O Case Studies

This repository contains two descriptions of data ecosystems written with [DEDL-O](https://w3id.org/dedl), the ontology of the Data Ecosystem Description Language.
They were used to develop and evaluate DEDL-O.
Besides the descriptions, it contains the answers to the competency questions of DEDL-O, the Arazzo workflows generated from the descriptions, and copies of the S³I description into which mistakes made while modeling were re-inserted.

| Case study | Modeled from | Participants | Technical elements | Endpoints | Processes (with tasks) | Parameter mappings |
|---|---|---|---|---|---|---|
| [Organizational S³I](organizational_s3i/) | source code and configuration | 1 | 15 | 13 | 6 (3) | 43 |
| [Catena-X](catena_x/) | standards and reference implementations | 4 | 19 | 18 | 7 (6) | 143 |

## Content

| Path | Content |
|---|---|
| `<case>/<case>_architecture.jsonld` | the description in JSON-LD |
| `<case>/<case>.generated.arazzo.yaml` | Arazzo 1.1 workflows generated with `dedl2arazzo` |
| `organizational_s3i/mistakes/` | six mistakes made while modeling S³I, each re-inserted into a copy of the description, and the findings of the validator (`results.md`) |
| `cq_results/` | answers to the competency questions per case study (CSV) and an overview (`summary.md`) |
| `run_cqs.py` | runs the competency questions over both descriptions |

Fields named `_comment` in the descriptions are notes for readers, e.g., the source of a dependency.
JSON-LD ignores them.

## Reproducing the results

The scripts use the ontology, the shapes and the tools of the [dedl repository](https://github.com/dedl-project/dedl).
By default, they expect it next to this repository:

```
git clone https://github.com/dedl-project/dedl
git clone https://github.com/dedl-project/Case-Studies
cd Case-Studies
pip install -r requirements.txt
```

| Step | Command |
|---|---|
| Validate both descriptions | `python ../dedl/shapes/validate.py --summary organizational_s3i/organizational_s3i_architecture.jsonld catena_x/catena_x_architecture.jsonld` |
| Answer the competency questions | `python run_cqs.py` |
| Re-insert the mistakes and validate the copies | `python organizational_s3i/mistakes/make_and_check.py` |
| Generate the Arazzo workflows | see the README of each case study |

`run_cqs.py` and `make_and_check.py` accept `--dedl PATH` if the dedl repository is located elsewhere.
The results in this repository were produced with DEDL-O 1.0.1.

## License

The descriptions, the results and the documentation are licensed under [CC BY 4.0](LICENSE).
The Python scripts are licensed under the GNU LGPL 3.0 or later, see [COPYING](COPYING) and [COPYING.LESSER](COPYING.LESSER).

## Citation

If you use these descriptions, please cite DEDL-O: [doi:10.5281/zenodo.24052637](https://doi.org/10.5281/zenodo.24052637).

Parts of the descriptions and of the code were developed with the assistance of Claude (Anthropic).
The authors reviewed all of it and are responsible for the content.
