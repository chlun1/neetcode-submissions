class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        uniques = set()

        for email in emails:
            splits = email.split("@")
            local, domain = splits[0], splits[1]
            local = local.split("+")[0].replace(".", "")
            uniques.add(local + "@" + domain)

        return len(uniques)
        