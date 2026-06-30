from src.normalizer.phone import PhoneNormalizer
from src.normalizer.email import EmailNormalizer
from src.normalizer.skills import SkillNormalizer
from src.normalizer.location import LocationNormalizer


class CandidateNormalizer:

    def normalize(self, candidate):

        candidate.emails = [

            EmailNormalizer.normalize(e)

            for e in candidate.emails

        ]

        candidate.emails = list(dict.fromkeys(candidate.emails))

        phones = []

        for phone in candidate.phones:

            p = PhoneNormalizer.normalize(phone)

            if p:

                phones.append(p)

        candidate.phones = list(dict.fromkeys(phones))

        candidate.skills = SkillNormalizer.normalize(
            candidate.skills
        )

        candidate.location = LocationNormalizer.normalize(
            candidate.location
        )

        return candidate