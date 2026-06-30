import re

from src.models.candidate import CandidateRecord


KNOWN_SKILLS = [

    "Python",
    "Java",
    "C++",
    "JavaScript",
    "React",
    "Node.js",
    "MongoDB",
    "Express",
    "SQL",
    "Git",
    "HTML",
    "CSS"

]


class ResumeExtractor:

    def extract(self, text: str):

        candidate = CandidateRecord()

        # -------------------
        # Name
        # -------------------

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        if lines:
            candidate.full_name = lines[0]

        # -------------------
        # Email
        # -------------------

        emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )

        candidate.emails = list(set(emails))

        # -------------------
        # Phone
        # -------------------

        phones = re.findall(
            r"(?:\+91[- ]?)?[6-9]\d{9}",
            text
        )

        candidate.phones = list(set(phones))

        # -------------------
        # Skills
        # -------------------

        lower = text.lower()

        found = []

        for skill in KNOWN_SKILLS:

            if skill.lower() in lower:

                found.append(skill)

        candidate.skills = found

        # -------------------
        # Education
        # -------------------

        education_keywords = [
            "Bachelor",
            "B.Tech",
            "B.E",
            "M.Tech",
            "Master",
            "University",
            "College"
        ]

        for line in lines:

            for keyword in education_keywords:

                if keyword.lower() in line.lower():

                    candidate.education.append(line)

                    break

        # -------------------
        # Experience
        # -------------------

        experience_keywords = [
            "Intern",
            "Engineer",
            "Developer",
            "Software",
            "Worked",
            "Experience"
        ]

        for line in lines:

            for keyword in experience_keywords:

                if keyword.lower() in line.lower():

                    candidate.experience.append(line)

                    break

        return candidate