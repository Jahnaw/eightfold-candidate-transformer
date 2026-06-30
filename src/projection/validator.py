from jsonschema import validate


SCHEMA = {
    "type": "object",
    "properties": {

        "candidate_id": {
            "type": ["string", "null"]
        },

        "candidate_name": {
            "type": ["string", "null"]
        },

        "emails": {
            "type": "array"
        },

        "phones": {
            "type": "array"
        },

        "company": {
            "type": ["string", "null"]
        },

        "headline": {
            "type": ["string", "null"]
        },

        "location": {
            "type": ["string", "null"]
        },

        "skills": {
            "type": "array"
        },

        "education": {
            "type": "array"
        },

        "experience": {
            "type": "array"
        }

    },

    "required": [

        "candidate_name",

        "emails",

        "phones"

    ]
}


class Validator:

    def validate(self, output):

        validate(
            instance=output,
            schema=SCHEMA,
        )

        return True