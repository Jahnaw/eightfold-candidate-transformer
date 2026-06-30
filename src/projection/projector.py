import json


class Projector:

    def project(self, canonical_candidate, config_path):

        with open(config_path, "r") as file:
            config = json.load(file)

        output = {}

        candidate = canonical_candidate.candidate.model_dump()

        for field in config["fields"]:

            output[field["path"]] = candidate.get(field["from"])

        if config.get("include_provenance", False):

            output["provenance"] = canonical_candidate.provenance

        if config.get("include_confidence", False):

            output["confidence"] = canonical_candidate.confidence

        return output