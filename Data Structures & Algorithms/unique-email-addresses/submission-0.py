import re
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique = 0
        past = set()
        for email in emails:
            local, domain = email.split("@")
            # process local
            #   ignore periods
            #   Ignore after plus sign
            # re.search(".*",local)
            local = local.replace(".","")
            new_local= local.partition("+")[0]
            if (new_local, domain) not in past:
                unique += 1
                past.add((new_local, domain))
        print(past)
        return unique
            
                



