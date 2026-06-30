class MergeStrategies:

    @staticmethod
    def resume_first(csv_value, resume_value):
        return resume_value if resume_value else csv_value

    @staticmethod
    def csv_first(csv_value, resume_value):
        return csv_value if csv_value else resume_value

    @staticmethod
    def union(csv_value, resume_value):
        csv_value = csv_value or []
        resume_value = resume_value or []

        merged = csv_value + resume_value

        unique = []

        for item in merged:
            if item not in unique:
                unique.append(item)

        return unique