SKILL_MAP = {

    "js": "JavaScript",

    "javascript": "JavaScript",

    "java script": "JavaScript",

    "reactjs": "React",

    "react.js": "React",

    "node": "Node.js",

    "nodejs": "Node.js",

    "mongodb": "MongoDB",

}


class SkillNormalizer:

    @staticmethod
    def normalize(skills):

        normalized = []

        for skill in skills:

            s = skill.strip().lower()

            normalized.append(

                SKILL_MAP.get(s, skill.strip())

            )

        return list(dict.fromkeys(normalized))